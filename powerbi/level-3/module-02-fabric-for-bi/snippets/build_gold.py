# Notebook: build_gold  (Fabric, PySpark)
# Attach meridian_lh as the default lakehouse before running.
# Reads bronze tables and files, writes the gold star schema as V-Ordered Delta tables.
# Re-runnable: every write uses mode("overwrite").

# ---- Cell 1: settings -------------------------------------------------------
# V-Order: Parquet write optimisation for VertiPaq / Direct Lake.
# Fabric has used two names for the setting across runtimes; setting both is harmless.
spark.conf.set("spark.sql.parquet.vorder.enabled", "true")
spark.conf.set("spark.sql.parquet.vorder.default", "true")
spark.conf.set("spark.microsoft.delta.optimizeWrite.enabled", "true")

from pyspark.sql import functions as F
from pyspark.sql.types import DecimalType

def write_gold(df, name):
    (df.write.format("delta").mode("overwrite")
       .option("overwriteSchema", "true")
       .saveAsTable(name))
    print(f"{name}: {spark.table(name).count():,} rows")

# ---- Cell 2: bronze tables for the dimensions you uploaded as files ---------
# Part A loaded only sales_all.csv to a table. Load the other CSVs to bronze tables here,
# so every gold table is built from a bronze or silver *table*, not from a raw file.
for name in ["stores", "customers"]:
    df = (spark.read.option("header", "true").option("inferSchema", "true")
                    .csv(f"Files/bronze/{name}.csv"))
    (df.write.format("delta").mode("overwrite").option("overwriteSchema", "true")
       .saveAsTable(f"bronze_{name}"))
    print(f"bronze_{name}: {df.count():,} rows")

# ---- Cell 3: gold_fact_sales ------------------------------------------------
# Load to Tables may have inferred some columns as strings; cast everything explicitly.
# Money columns become DECIMAL so SUM() in the SQL endpoint is exact to the cent.
money = DecimalType(12, 2)
sales = spark.table("bronze_sales")
fact = (sales
    .select(
        F.col("OrderID").cast("string"),
        F.col("OrderLineID").cast("string"),
        F.to_date(F.col("OrderDate")).alias("OrderDate"),
        F.to_date(F.col("ShipDate")).alias("ShipDate"),
        F.col("CustomerID").cast("string"),
        F.col("ProductID").cast("int"),
        F.col("StoreID").cast("string"),
        F.col("Quantity").cast("int"),
        F.col("UnitPrice").cast(money),
        F.col("Discount").cast(DecimalType(5, 2)),
        F.col("LineTotal").cast(money),
        F.col("LineCost").cast(money),
        F.col("PromoCode").cast("string"))
    .withColumn("LineMargin", (F.col("LineTotal") - F.col("LineCost")).cast(money))
    .withColumn("OrderDateKey", F.date_format("OrderDate", "yyyyMMdd").cast("int")))
write_gold(fact, "gold_fact_sales")          # expect 169,502

# ---- Cell 4: gold_dim_product (from silver_products built by the Dataflow Gen2) -----
# Fallback if Part B was skipped: comment the first line and uncomment the two below.
prod = spark.table("silver_products")
# prod = (spark.read.option("header", "true").option("inferSchema", "true")
#              .csv("Files/bronze/products.csv"))
dim_product = (prod
    .select("ProductID", "SKU", "ProductName", "Category", "Subcategory", "Brand",
            "Color", "Size", "UnitCost", "ListPrice", "Weight_g", "LaunchDate", "Status")
    .withColumn("ProductID", F.col("ProductID").cast("int"))
    .withColumn("UnitCost", F.col("UnitCost").cast(money))
    .withColumn("ListPrice", F.col("ListPrice").cast(money))
    .withColumn("LaunchDate", F.to_date("LaunchDate"))
    .dropDuplicates(["ProductID"]))
write_gold(dim_product, "gold_dim_product")   # expect 343

# ---- Cell 5: gold_dim_store and gold_dim_customer ---------------------------
dim_store = (spark.table("bronze_stores")
    .withColumn("OpenDate", F.to_date("OpenDate"))
    .withColumn("SquareFeet", F.col("SquareFeet").cast("int")))
write_gold(dim_store, "gold_dim_store")       # expect 40

dim_customer = (spark.table("bronze_customers")
    .withColumn("BirthDate", F.to_date("BirthDate"))
    .withColumn("JoinDate", F.to_date("JoinDate"))
    .withColumn("MarketingOptIn", F.col("MarketingOptIn").cast("boolean")))
write_gold(dim_customer, "gold_dim_customer") # expect 24,000

# ---- Cell 6: gold_dim_date, generated 2022-01-01 to 2026-12-31 --------------
# Same columns as shared-data dates.csv. Meridian's fiscal year starts 1 October:
# FY = calendar year + 1 for Oct-Dec; FQ1 = Oct-Dec, FQ2 = Jan-Mar, FQ3 = Apr-Jun, FQ4 = Jul-Sep.
dates = spark.sql("""
    SELECT explode(sequence(to_date('2022-01-01'), to_date('2026-12-31'), interval 1 day)) AS Date
""")
m = F.month("Date")
dim_date = (dates
    .withColumn("DateKey",       F.date_format("Date", "yyyyMMdd").cast("int"))
    .withColumn("Year",          F.year("Date"))
    .withColumn("Quarter",       F.concat(F.lit("Q"), F.quarter("Date").cast("string")))
    .withColumn("YearQuarter",   F.concat(F.col("Year").cast("string"), F.lit("-"), F.col("Quarter")))
    .withColumn("MonthNumber",   m)
    .withColumn("MonthName",     F.date_format("Date", "MMMM"))
    .withColumn("MonthShort",    F.date_format("Date", "MMM"))
    .withColumn("YearMonth",     F.date_format("Date", "yyyy-MM"))
    # Spark dayofweek: 1 = Sunday ... 7 = Saturday. Convert to 1 = Monday ... 7 = Sunday.
    .withColumn("DayOfWeek",     ((F.dayofweek("Date") + 5) % 7) + 1)
    .withColumn("DayName",       F.date_format("Date", "EEEE"))
    .withColumn("IsWeekend",     F.col("DayOfWeek") >= 6)
    .withColumn("FiscalYear",    F.when(m >= 10, F.col("Year") + 1).otherwise(F.col("Year")))
    .withColumn("FiscalQuarter", F.concat(F.lit("FQ"), ((((m + 2) % 12) / 3).cast("int") + 1).cast("string"))))
write_gold(dim_date, "gold_dim_date")         # expect 1,826

# ---- Cell 7: verify ----------------------------------------------------------
display(spark.sql("""
    SELECT COUNT(*)            AS Rows,
           SUM(LineTotal)      AS Revenue,
           SUM(LineMargin)     AS Margin,
           COUNT(DISTINCT OrderID) AS Orders,
           SUM(Quantity)       AS Units
    FROM gold_fact_sales
"""))
# Expect: 169,502 | 50,613,219.96 | 23,292,778.06 | 108,695 | 210,224

display(spark.sql("""
    SELECT d.FiscalYear, ROUND(SUM(f.LineTotal), 2) AS Revenue
    FROM gold_fact_sales f JOIN gold_dim_date d ON f.OrderDate = d.Date
    GROUP BY d.FiscalYear ORDER BY d.FiscalYear
"""))
# Expect FY2026 (Oct 2025 - Sep 2026) = 12,961,664.15
