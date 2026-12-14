# Lab 02: Build Meridian's lakehouse and Direct Lake model

**Course:** Power BI · Level 3 · Module 02
**Time:** 90 minutes (Parts A–E ≈ 80 min, Part F ≈ 10 min reading). If you are short of time, do Part F as homework.
**Stakeholder request:** Sam Kowalczyk (IT / Data Platform lead) asks: "Land every Meridian extract in a Fabric lakehouse, clean it once, build the star schema there, and give the analysts a Direct Lake model so we stop babysitting refreshes."
**You will build:** a workspace on a Fabric trial capacity, a lakehouse with bronze, silver and gold Delta tables, a Dataflow Gen2, a PySpark notebook, a Direct Lake semantic model with a report, and a daily pipeline that runs it all.
**Start from:** the raw CSV files; `Meridian-L3-M01.pbip` is not opened in this lab (keep it: Module 3 reopens it). See *Rejoining* below.
**Save as:** Fabric items in the workspace **Meridian Fabric (Dev)** plus `Meridian-L3-M02.pbip`

## Before you start

- Files needed:
  - `shared-data/data/L1-core/`: `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv`
  - `shared-data/data/L1-core/messy/products_export_raw.csv`
  - `shared-data/data/L2-analyst/`: `returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv` (uploaded for later modules; not used today)
  - This folder's `snippets/`: `silver_products.m`, `build_gold.py`, `verify_gold.sql`, `measures.dax`
- Requirements: a Fabric trial capacity (or any F SKU) and permission to create a workspace. Power BI Desktop (current monthly release) for Part D step D7 onward. If you do not have a capacity, follow the **Fallback** box at the end of each part: you will build the same tables with Power Query / Dataflows Gen1 and an Import model and still save `Meridian-L3-M02.pbip`.
- Concepts from the lecture this lab exercises, in lecture order: the lakehouse and its SQL analytics endpoint (Section 1), Load to Tables (the "Demo: land a CSV" slide), Dataflows Gen2 with a Lakehouse destination (the "Dataflows Gen2 vs Gen1" slide), PySpark read → transform → write Delta and V-Order (the "PySpark for BI people" and "V-Order, guardrails and fallback" slides), medallion layers (the "Medallion architecture for Meridian" slide), Direct Lake models, framing and DirectLakeBehavior (Section 3), data pipelines (the "A data pipeline, step by step" slide), OneLake shortcuts (the "OneLake: one copy of the data" slide).

### Rejoining if you don't have the previous file

Nothing from Module 1 is needed. The lab starts from the CSV files above. If you already have a Fabric workspace from Level 2 Module 11, you may reuse it instead of creating a new one, but create a **new** lakehouse named `meridian_lh` so names match the checkpoints.

### Starting the Fabric trial

1. Sign in to the Fabric portal (app.fabric.microsoft.com or app.powerbi.com) with your course account.
2. Open the **Account manager** (your profile picture, top right) and look for the **Start trial** button. Accept. If the button is missing, your tenant admin has disabled trials; ask the instructor for a workspace on the class capacity and skip to Part A step 3.

---

## Part A: Workspace, lakehouse and bronze (≈15 min)

### A1. Create the workspace

1. In the left navigation choose **Workspaces → New workspace**.
2. Name it **Meridian Fabric (Dev)**. Expand **Advanced**.
3. Under **License mode** choose **Trial** (or **Fabric capacity** and pick the class capacity). Click **Apply**.

> 📷 _Screenshot: the new, empty workspace with the trial diamond icon next to its name._

### A2. Create the lakehouse

4. In the workspace click **New item** and choose **Lakehouse** (it is in the *Store data* group).
5. Name it `meridian_lh`. If a **Lakehouse schemas** option is offered, leave it **off** so tables appear directly under `dbo` in the SQL analytics endpoint and the snippets work unchanged. Click **Create**.
6. The lakehouse explorer opens with two nodes on the left: **Tables** and **Files**.

### A3. Upload the CSVs to Files/bronze

7. Right-click (or use the **…** menu on) **Files → New subfolder**. Name it `bronze`.
8. Inside `bronze`, create a second subfolder `messy`.
9. Select the `bronze` folder, then **Upload → Upload files**. Browse to `shared-data/data/L1-core/` and select `products.csv`, `stores.csv`, `customers.csv`, `dates.csv` and `sales_all.csv`. Click **Upload**. `sales_all.csv` is about 15 MB; wait for the green check marks.
10. Repeat for `shared-data/data/L2-analyst/`: upload `returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv` and `employees.csv` into `bronze`.
11. Select `bronze/messy` and upload `shared-data/data/L1-core/messy/products_export_raw.csv`.

> 📷 _Screenshot: the Files/bronze folder listing nine CSV files and the messy subfolder._

### A4. Load sales_all.csv to a Delta table

12. In `Files/bronze`, open the **…** menu on `sales_all.csv` and choose **Load to Tables → New table**.
13. Table name: `bronze_sales`. Keep the defaults (file type CSV, header row on, comma separator). Click **Load**.
14. A notification shows the load running; it takes about a minute. When it finishes, expand **Tables** and click `bronze_sales` to preview it.

### A5. Check it in the SQL analytics endpoint

15. At the top right of the lakehouse explorer, use the mode switch (it reads **Lakehouse**) and change it to **SQL analytics endpoint**.
16. Click **New SQL query** and run:

```sql
SELECT COUNT(*) AS Rows FROM dbo.bronze_sales;
```

17. If `bronze_sales` is not listed yet, wait a minute: the endpoint syncs metadata asynchronously. The endpoint's **…** menu also has a refresh action.

> ✅ **Checkpoint A:** the query returns **169,502**. Files/bronze holds **10** CSV files (9 plus `messy/products_export_raw.csv`). If the count is 169,503, the header row was loaded as data: delete the table (**… → Delete**) and repeat step 12 with the header option on.

> 🔁 **Fallback A (no capacity):** open Power BI Desktop, **Home → Get data → Text/CSV**, load the five L1-core files from `shared-data/data/L1-core/` as `bronze_sales`, `bronze_products`, `bronze_stores`, `bronze_customers`, `bronze_dates`. In Power Query, confirm `bronze_sales` has 169,502 rows after **Close & Apply** (Table view status bar). Save as `Meridian-L3-M02-fallback.pbix` for now.

---

## Part B: Dataflow Gen2 cleans products into silver (≈15 min)

Sam wants the Level 1 Module 3 cleaning recipe to run in Fabric, not on an analyst's laptop.

1. Return to the workspace and choose **New item → Dataflow Gen2** (in the *Get data* group). Rename it `df_silver_products` (click the name at the top left).
2. **Get data → More…**, search for **Lakehouse** and choose it. Pick `meridian_lh`, expand **Files → bronze → messy** and tick `products_export_raw.csv`. Click **Create**.
3. The Power Query Online editor opens with the raw file: two junk rows at the top, headers in row 3. Rename the query `silver_products` (right-click the query in the Queries pane → **Rename**).
4. **Home → Advanced editor**. Keep your generated `Source` and navigation steps (they contain your workspace and lakehouse IDs). Replace everything from the `Csv.Document` step to the `in` clause with the corresponding steps from `snippets/silver_products.m`, shown in full here. Make sure the first cleaning step references the name of **your** last navigation step (the one that ends in `[Content]`).

```m
    #"Imported CSV" = Csv.Document(RawFile, [Delimiter = ",", Columns = 12, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    #"Removed Top Rows" = Table.Skip(#"Imported CSV", 2),
    #"Promoted Headers" = Table.PromoteHeaders(#"Removed Top Rows", [PromoteAllScalars = true]),
    #"Trimmed Text" = Table.TransformColumns(#"Promoted Headers", {{"Category", Text.Trim, type text}}),
    #"Capitalized Each Word" = Table.TransformColumns(#"Trimmed Text", {{"Category", Text.Proper, type text}}),
    #"Trimmed Text1" = Table.TransformColumns(#"Capitalized Each Word", {{"Product Name", Text.Trim, type text}}),
    #"Cleaned Text" = Table.TransformColumns(#"Trimmed Text1", {{"Product Name", Text.Clean, type text}}),
    #"Replaced Value" = Table.ReplaceValue(#"Cleaned Text", "N/A", null, Replacer.ReplaceValue, {"Unit Cost ($)"}),
    #"Changed Type" = Table.TransformColumnTypes(#"Replaced Value", {{"Unit Cost ($)", Currency.Type}}),
    #"Replaced Value1" = Table.ReplaceValue(#"Changed Type", "$", "", Replacer.ReplaceText, {"List Price"}),
    #"Changed Type1" = Table.TransformColumnTypes(#"Replaced Value1", {{"List Price", Currency.Type}}),
    #"Removed Duplicates" = Table.Distinct(#"Changed Type1"),
    #"Split Column by Delimiter" = Table.SplitColumn(#"Removed Duplicates", "Color/Size",
        Splitter.SplitTextByDelimiter(" / ", QuoteStyle.Csv), {"Color/Size.1", "Color/Size.2"}),
    #"Renamed Columns" = Table.RenameColumns(#"Split Column by Delimiter", {
        {"Color/Size.1", "Color"}, {"Color/Size.2", "Size"},
        {"Product Id", "ProductID"}, {"Product Name", "ProductName"},
        {"Unit Cost ($)", "UnitCost"}, {"List Price", "ListPrice"}}),
    #"Changed Type2" = Table.TransformColumnTypes(#"Renamed Columns", {
        {"ProductID", Int64.Type}, {"SKU", type text}, {"ProductName", type text},
        {"Category", type text}, {"Subcategory", type text}, {"Brand", type text},
        {"Weight_g", Int64.Type}, {"LaunchDate", type date}, {"Status", type text},
        {"Color", type text}, {"Size", type text}})
in
    #"Changed Type2"
```

5. Click **OK**. The preview shows 13 typed columns. Enable **View → Column profile** and check **Category** reads **7 distinct**.
6. Add the destination: at the bottom right of the editor (the **Data destination** area; it is also under **Home → Add data destination**) choose **Lakehouse**.
7. Pick `meridian_lh`. Choose **New table**, name `silver_products`. Click **Next**.
8. On the settings page set **Update method** to **Replace**. Every column should show a destination type; if one shows a warning, go back and set its type in the query. Click **Save settings**.
9. **Home → Save & run** (the button may read **Publish** in older tenants). Return to the workspace; the dataflow shows a refresh in progress. Wait for it to finish (one to three minutes; the first run also provisions staging).

> 📷 _Screenshot: the Power Query Online editor with the silver_products query, 13 columns, and the Lakehouse destination badge at the bottom right._

10. Open `meridian_lh` in **SQL analytics endpoint** mode and run:

```sql
SELECT COUNT(*) AS Rows, COUNT(DISTINCT Category) AS Categories, COUNT(UnitCost) AS CostsPresent
FROM dbo.silver_products;
```

> ✅ **Checkpoint B:** **343** rows, **7** categories, **331** non-null UnitCost (343 − 12 `N/A`). If you see 361 rows, `Table.Distinct` is missing. If you see 7 categories but only 6 after a re-run, a trailing-space variant survived: check that Trim ran on **Category** before Capitalize Each Word.

> 🔁 **Fallback B (no capacity):** in Desktop, **Home → Transform data**, **New source → Text/CSV** for `products_export_raw.csv`, open **Advanced editor** and paste the steps above after a `Source = Csv.Document(File.Contents("…/products_export_raw.csv"), …)` line (replace `RawFile` with `Source` and remove the Lakehouse lines). Name the query `silver_products`. Checkpoint: 343 rows in Table view. If you have a Pro workspace, you can instead build a **Dataflow Gen1** with the same steps, sourcing the file from OneDrive/SharePoint (Gen1 cannot read your local disk), and connect to it with the Dataflows connector.

---

## Part C: Notebook builds the gold layer (≈20 min)

1. In the workspace choose **New item → Notebook** (in the *Prepare data* or *Develop* group, depending on your tenant's layout). Rename it `nb_build_gold`.
2. In the notebook's **Explorer** pane on the left, add the lakehouse: **Add data items → Existing data sources** (or the **Lakehouses → Add** action) and pick `meridian_lh`. It becomes the default lakehouse, which makes the `Files/…` paths and table names in the code resolve.
3. Make sure the language selector at the top reads **PySpark (Python)**.
4. Open `snippets/build_gold.py`. It is laid out as seven cells separated by `# ---- Cell N` comments. Paste each cell into its own notebook cell (use **+ Code** between cells). Cell 1, the settings cell, is:

```python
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
```

5. **Run all** (toolbar). The first run starts a Spark session, which takes 10–60 seconds; the whole notebook then takes two to four minutes. Each cell prints a row count as it writes.
6. Read Cell 3 while it runs. It casts every column of `bronze_sales` explicitly (Load to Tables may have inferred strings), converts money columns to `DECIMAL(12,2)` so the SQL endpoint's `SUM` is exact, and adds `LineMargin`:

```python
.withColumn("LineMargin", (F.col("LineTotal") - F.col("LineCost")).cast(money))
```

7. Read Cell 6. It generates `gold_dim_date` for 2022-01-01 to 2026-12-31 with the same columns as `dates.csv`. The fiscal logic is Meridian's October year start:

```python
.withColumn("FiscalYear",    F.when(m >= 10, F.col("Year") + 1).otherwise(F.col("Year")))
.withColumn("FiscalQuarter", F.concat(F.lit("FQ"), ((((m + 2) % 12) / 3).cast("int") + 1).cast("string")))
```

8. When Cell 7 finishes, its first `display` table should read 169,502 rows, revenue 50,613,219.96, margin 23,292,778.06, orders 108,695, units 210,224.
9. Refresh the lakehouse explorer (the **…** menu on **Tables → Refresh**). You should see `bronze_customers`, `bronze_sales`, `bronze_stores`, `gold_dim_customer`, `gold_dim_date`, `gold_dim_product`, `gold_dim_store`, `gold_fact_sales`, `silver_products`.
10. Switch to the **SQL analytics endpoint** and run `snippets/verify_gold.sql`. Its first query is:

```sql
SELECT COUNT(*)                 AS [Rows],
       SUM(LineTotal)           AS Revenue,
       SUM(LineCost)            AS Cost,
       SUM(LineMargin)          AS Margin,
       COUNT(DISTINCT OrderID)  AS Orders,
       SUM(Quantity)            AS Units
FROM dbo.gold_fact_sales;
```

> 📷 _Screenshot: the SQL query results grid showing 169502 | 50613219.96 | 27320441.90 | 23292778.06 | 108695 | 210224._

> ✅ **Checkpoint C:** `gold_fact_sales` **169,502** rows, revenue **50,613,219.96**, margin **23,292,778.06**; `gold_dim_product` **343**; `gold_dim_store` **40**; `gold_dim_customer` **24,000**; `gold_dim_date` **1,826** with **522** weekend days; revenue for `FiscalYear` 2026 through the date join = **12,961,664.15**. Method: pandas over `sales_all.csv` with FY = year + 1 when month ≥ 10, matching `REFERENCE_NUMBERS.md`.

> 🔁 **Fallback C (no capacity):** in Desktop's Power Query, rename `bronze_sales` to `gold_fact_sales` and add a custom column `LineMargin = [LineTotal] - [LineCost]` (Fixed decimal number); rename `bronze_stores` → `gold_dim_store`, `bronze_customers` → `gold_dim_customer`, `bronze_dates` → `gold_dim_date`, and `silver_products` → `gold_dim_product`. Close & Apply. Verify with a card: SUM of LineMargin = $23,292,778.06.

---

## Part D: Direct Lake semantic model, report and comparison with Import (≈25 min)

### D1. Create the model from the lakehouse

1. Open `meridian_lh` (Lakehouse mode). On the ribbon choose **New semantic model**.
2. Name it `Meridian Gold`. Tick only the five `gold_` tables. Click **Confirm**. The web modeling view opens (it looks like Desktop's Model view, with a Data pane and a Properties pane).
3. Create four relationships by dragging the many-side column onto the one-side column, or with **Manage relationships → New**:

| From (many) | To (one) | Cardinality | Direction |
|---|---|---|---|
| gold_fact_sales[ProductID] | gold_dim_product[ProductID] | Many to one | Single |
| gold_fact_sales[StoreID] | gold_dim_store[StoreID] | Many to one | Single |
| gold_fact_sales[CustomerID] | gold_dim_customer[CustomerID] | Many to one | Single |
| gold_fact_sales[OrderDate] | gold_dim_date[Date] | Many to one | Single |

4. Select `gold_dim_date`, open its table menu and choose **Mark as date table**, picking the `Date` column.
5. Select `gold_fact_sales` and use **New measure** six times, pasting from `snippets/measures.dax`:

```dax
Total Revenue = SUM ( gold_fact_sales[LineTotal] )
Total Cost = SUM ( gold_fact_sales[LineCost] )
Total Margin = SUM ( gold_fact_sales[LineMargin] )
Margin % = DIVIDE ( [Total Margin], [Total Revenue] )
Order Count = DISTINCTCOUNT ( gold_fact_sales[OrderID] )
Units Sold = SUM ( gold_fact_sales[Quantity] )
```

6. Set the format of **Margin %** to percentage with 2 decimals, and the four money measures to currency with 2 decimals, in the Properties pane. Hide the key columns on `gold_fact_sales`. Changes in the web modeling view save automatically.

> 📷 _Screenshot: the web modeling view with gold_fact_sales in the centre, four relationship lines, and six measures listed under the fact table._

### D2. Quick report

7. From the model's ribbon choose **New report** (or in the workspace, **… → Create report** on `Meridian Gold`). Add a **card** with *Total Revenue*, a **matrix** with `gold_dim_date[Year]` on rows, `gold_dim_product[Category]` on columns and *Total Revenue* as values, and a **bar chart** of *Total Margin* by `gold_dim_store[Region]`. Save the report as `Meridian Gold Report` in the workspace.

> ✅ **Checkpoint D1:** card = **$50,613,219.96**; matrix row 2025 = **$11,815,659.61** and Water Sports × 2025 = **$4,634,831.55**; Region Online margin bar is the longest. Order Count on a card = **108,695**.

### D3. Live-connect from Desktop and save the PBIP

8. Open Power BI Desktop. **Home → OneLake catalog → Power BI semantic models**, pick `Meridian Gold` in *Meridian Fabric (Dev)* and click **Connect**. This is a live connection; the status bar reads *Connected live to the Power BI semantic model*.
9. Rebuild the three visuals from D2 on page 1 and name the page **Overview**. Add a page **Margin** with a matrix of *Margin %* by Category and Year.
10. **File → Save as**, choose the **Power BI project files (.pbip)** type, and save as `Meridian-L3-M02.pbip`. (If PBIP is not offered, enable it under **File → Options and settings → Options → Preview features**, restart Desktop, and save again. Level 2 Module 11 covered the PBIP folder layout.)

### D4. Observe fallback with DirectLakeBehavior

11. Back in Desktop, open **View → Performance Analyzer → Start recording**, then **Refresh visuals**. Expand the card's entry: you see a *DAX query* line and a duration, and no *Direct query* line. That means Direct Lake served the query from memory. Note the duration.
12. In the Fabric portal open `Meridian Gold` in the web modeling view. Click an empty area of the canvas so the Properties pane shows **model-level** properties, and find the **Direct Lake behavior** setting (it may sit in an *Advanced* group). Options are **Automatic**, **Direct Lake only** and **DirectQuery only**. Set **DirectQuery only**. (If your tenant does not show the property here, it is also exposed through the XMLA endpoint as the model property `DirectLakeBehavior`, which you can change in Tabular Editor 2 as taught in Module 5.)
13. In Desktop run Performance Analyzer again. Each visual now shows a *Direct query* line, and the matrix is noticeably slower. This is what fallback looks like: same numbers, slower path, visible in Performance Analyzer.
14. Set the property back to **Automatic**. Run Performance Analyzer once more; the *Direct query* lines disappear after the first (transcoding) query.

> ✅ **Checkpoint D2:** under *DirectQuery only*, every visual shows a *Direct query* line; under *Automatic*, none do and totals are identical. Write down the matrix duration under each mode.

### D5. Compare framing with an Import refresh

15. In the workspace, hover over `Meridian Gold` and click **Refresh now**. This triggers framing. Open **… → Refresh history**: the duration is typically **under 15 seconds**, because no rows are copied.
16. Build the Import comparison: in Desktop, **File → New**, then **Home → OneLake catalog → Lakehouses**, pick `meridian_lh`, choose **Connect to SQL endpoint** and select the five `gold_` tables with **Import** mode, **Load**. Add `Total Revenue` and confirm $50,613,219.96. **Publish** this file to *Meridian Fabric (Dev)* as `Meridian Gold Import`.
17. In the workspace, **Refresh now** on `Meridian Gold Import`, then read its **Refresh history** duration.

> ✅ **Checkpoint D3:** both models report **$50,613,219.96**. Framing of `Meridian Gold` completes in seconds; the Import refresh of `Meridian Gold Import` takes noticeably longer (typically one to three minutes on a trial capacity, because 169,502 fact rows plus 24,000 customers are copied through the SQL endpoint). Record both durations; exact times vary with capacity load.

> 🔁 **Fallback D (no capacity):** in your fallback Desktop file, create the four relationships in **Model view**, mark `gold_dim_date` as the date table (**Table tools → Mark as date table**), add the six measures from `snippets/measures.dax`, build the Overview and Margin pages and save as `Meridian-L3-M02.pbip`. Checkpoint D1 numbers apply unchanged. Skip D4 and D5; read them and answer: which Performance Analyzer line indicates fallback? (*Direct query*.)

---

## Part E: Daily pipeline: dataflow, then notebook (≈10 min)

1. In the workspace choose **New item → Data pipeline** (in the *Get data* group). Name it `pl_daily_gold`.
2. On the **Activities** tab add a **Dataflow** activity. In its **Settings** tab choose workspace *Meridian Fabric (Dev)* and dataflow `df_silver_products`. Rename the activity `Build silver` on the **General** tab.
3. Add a **Notebook** activity. In **Settings** pick `nb_build_gold`. Rename it `Build gold`.
4. Drag from the green **On success** handle of *Build silver* to *Build gold*. The notebook now runs only after the dataflow succeeds.
5. Optional: add an **Office 365 Outlook** activity connected to the red **On failure** handle of each activity, addressed to yourself, so Sam's team gets a mail when a load fails.
6. **Home → Run** to execute once. Watch the **Output** pane: *Build silver* then *Build gold*, both *Succeeded*. Total time is roughly the two run times from Parts B and C added together.
7. **Home → Schedule**. Turn **Scheduled run** on, **Repeat** daily, **Time** 02:00, your time zone, start date today. **Apply**. Then **Home → Save**.
8. After the run, the Direct Lake model needs no action: with automatic updates on, framing happens when the Delta tables change. Open the report and confirm the numbers are unchanged (the pipeline rebuilt identical tables).

> 📷 _Screenshot: the pipeline canvas with two activities connected by a green On success arrow, and the Output pane showing both Succeeded._

> ✅ **Checkpoint E:** the pipeline run shows **2** activities succeeded; `Meridian Gold Report` still shows **$50,613,219.96**; the SQL endpoint still returns **169,502** for `gold_fact_sales` (the overwrite replaced the table with identical content).

> 🔁 **Fallback E (no capacity):** publish your Import PBIP to a Pro workspace and configure **Scheduled refresh** daily at 02:00 (a gateway is needed for local files; if none, read the steps). A Dataflow Gen1 can be chained before the model refresh only by scheduling it earlier; there is no dependency arrow outside Fabric pipelines. Note that difference.

---

## Part F: OneLake shortcut exercise (≈10 min, reading unless you have a second workspace)

Shortcuts let another team read your gold tables without copying them. Read the steps; perform them only if the instructor has provided a second workspace or you own one.

1. In the second workspace create a lakehouse `finance_lh`.
2. In its explorer, right-click **Tables → New shortcut**.
3. Under *Internal sources* choose **Microsoft OneLake**. Pick `meridian_lh` in *Meridian Fabric (Dev)*, expand **Tables**, tick `gold_fact_sales` and `gold_dim_date`, and **Create**.
4. The two tables appear in `finance_lh` with a link badge. Query them from `finance_lh`'s SQL analytics endpoint: `SELECT COUNT(*) FROM dbo.gold_fact_sales` returns 169,502 without a single byte copied.
5. Try to write to the shortcut table from a notebook in `finance_lh`. It fails: a shortcut to a table is read-only from the shortcut side; writes happen in the source lakehouse.

Answer these in your notes:

- **F1.** Where is the data physically stored after the shortcut is created? *(In `meridian_lh` only; the shortcut is a pointer in `finance_lh`'s metadata.)*
- **F2.** Lena's Finance team should see gold tables but never `Files/bronze`. Which two mechanisms achieve that? *(Share only `finance_lh` with shortcuts to the gold tables; or grant a OneLake data access role on `meridian_lh` scoped to the `Tables/gold_*` paths. Workspace Viewer alone would expose everything readable in the workspace.)*
- **F3.** Can a Direct Lake model in the Finance workspace be built on the shortcut tables? *(Yes. Direct Lake reads the Delta files the shortcut points to. The reading identity still needs access to the source.)*
- **F4.** Name two external sources a shortcut can point at besides another Fabric lakehouse. *(ADLS Gen2, Amazon S3, Google Cloud Storage, Dataverse.)*

> ✅ **Checkpoint F:** four written answers. If you did the hands-on version: `finance_lh` shows 2 shortcut tables and `SELECT COUNT(*)` returns **169,502**.

---

## Wrap-up

- Save your Desktop file as `Meridian-L3-M02.pbip` (live-connected to `Meridian Gold`, or the Import fallback).
- Leave the workspace **Meridian Fabric (Dev)** and the lakehouse `meridian_lh` in place: Modules 6, 7, 9 and 10 reuse them.
- What you built: a medallion lakehouse (bronze CSVs and `bronze_sales`, `silver_products`, five `gold_` tables with V-Order), a Dataflow Gen2 and a PySpark notebook, a Direct Lake semantic model with six measures and a report, a daily pipeline, and a comparison showing framing in seconds against an Import refresh in minutes.
- What's next: Module 3 teaches incremental refresh on an Import model against `meridian.db`, for the many cases where Direct Lake is not available. Because today's `Meridian-L3-M02.pbip` is a live connection (no Power Query, no `Sales` table of its own), Module 3 reopens `Meridian-L3-M01.pbip`. Keep both.

## Stretch goals

1. **Fiscal YTD on Direct Lake.** Add `Revenue FYTD = TOTALYTD ( [Total Revenue], gold_dim_date[Date], "30/09" )` and show it in a matrix by FiscalYear and MonthShort. — *Answer:* the FY2026 row ends at $12,961,664.15 in September 2026 (Oct 2025 to Sep 2026). It works because `gold_dim_date` is marked as a date table and the relationship is on a true date column.
2. **Append and frame.** In a new notebook cell run `spark.sql("INSERT INTO gold_fact_sales SELECT * FROM gold_fact_sales WHERE OrderLineID = 'SO-100001-1'")`, then **Refresh now** on `Meridian Gold` and look at the card. — *Answer:* revenue rises by $89.24 to $50,613,309.20 and the row count to 169,503. Framing took seconds. Remove the extra row with `DELETE FROM gold_fact_sales WHERE OrderLineID = 'SO-100001-1' AND ...`, or simply re-run the notebook, which overwrites the table; refresh again and the card returns to $50,613,219.96. (With automatic updates on, the model may frame itself before you click Refresh.)
3. **Count the Parquet files.** In the lakehouse explorer, switch **Tables** to the file view (**… → View files** on `gold_fact_sales`) and count the `.parquet` files and the entries in `_delta_log`. — *Answer:* a handful of Parquet files (optimize-write targets large files, so often 1–4 for 169,502 rows) and one JSON commit per write you performed; each notebook run adds a commit. Fewer, larger files is what Direct Lake likes, and it is why the notebook enabled optimize write.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `bronze_sales` or a `gold_` table is missing in the SQL analytics endpoint | Metadata sync lag between the lakehouse and the endpoint | Wait a minute, or use the endpoint's refresh action; check the table exists in Lakehouse mode |
| Notebook cell fails with `Path does not exist: Files/bronze/…` | No default lakehouse attached, or files uploaded to a different folder | Add `meridian_lh` in the notebook Explorer and confirm it is marked as default; check the folder name is `bronze` |
| Dataflow Gen2 refuses to save the destination: column type warning | A column is still type `any` (untyped) | Make sure `#"Changed Type2"` is the last step and covers all 13 columns |
| `silver_products` has 361 rows | `Table.Distinct` step missing or placed before Promote Headers | Check the step order matches the snippet; duplicates must be removed after types are set |
| `SUM(LineTotal)` shows 50613219.9599999 or similar | Money columns left as `double` | Cell 3 casts to `DecimalType(12, 2)`; re-run the notebook and refresh the model |
| Direct Lake model shows every visual slow and a *Direct query* line | Fallback: DirectLakeBehavior set to DirectQuery only, or a guardrail / unsupported object | Set the property back to Automatic; keep only Delta tables (no SQL views) in the model |
| Desktop cannot find `Meridian Gold` in the OneLake catalog | Workspace not on a capacity, or you lack Build permission | Confirm the workspace license mode and that you are at least a Contributor |

## Answer key

All formulas used in this lab, in order:

```m
// Part B: silver_products (cleaning steps; see snippets/silver_products.m for the full query)
= Csv.Document(RawFile, [Delimiter = ",", Columns = 12, Encoding = 65001, QuoteStyle = QuoteStyle.Csv])
= Table.Skip(#"Imported CSV", 2)
= Table.PromoteHeaders(#"Removed Top Rows", [PromoteAllScalars = true])
= Table.TransformColumns(#"Promoted Headers", {{"Category", Text.Trim, type text}})
= Table.TransformColumns(#"Trimmed Text", {{"Category", Text.Proper, type text}})
= Table.TransformColumns(#"Capitalized Each Word", {{"Product Name", Text.Trim, type text}})
= Table.TransformColumns(#"Trimmed Text1", {{"Product Name", Text.Clean, type text}})
= Table.ReplaceValue(#"Cleaned Text", "N/A", null, Replacer.ReplaceValue, {"Unit Cost ($)"})
= Table.TransformColumnTypes(#"Replaced Value", {{"Unit Cost ($)", Currency.Type}})
= Table.ReplaceValue(#"Changed Type", "$", "", Replacer.ReplaceText, {"List Price"})
= Table.TransformColumnTypes(#"Replaced Value1", {{"List Price", Currency.Type}})
= Table.Distinct(#"Changed Type1")
= Table.SplitColumn(#"Removed Duplicates", "Color/Size", Splitter.SplitTextByDelimiter(" / ", QuoteStyle.Csv), {"Color/Size.1", "Color/Size.2"})
= Table.RenameColumns(#"Split Column by Delimiter", {{"Color/Size.1", "Color"}, {"Color/Size.2", "Size"}, {"Product Id", "ProductID"}, {"Product Name", "ProductName"}, {"Unit Cost ($)", "UnitCost"}, {"List Price", "ListPrice"}})
= Table.TransformColumnTypes(#"Renamed Columns", {{"ProductID", Int64.Type}, {"SKU", type text}, {"ProductName", type text}, {"Category", type text}, {"Subcategory", type text}, {"Brand", type text}, {"Weight_g", Int64.Type}, {"LaunchDate", type date}, {"Status", type text}, {"Color", type text}, {"Size", type text}})
```

```python
# Part C: the write pattern and the two columns that carry business logic (full code: snippets/build_gold.py)
spark.conf.set("spark.sql.parquet.vorder.enabled", "true")
df.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(name)
.withColumn("LineMargin", (F.col("LineTotal") - F.col("LineCost")).cast(money))
.withColumn("FiscalYear", F.when(m >= 10, F.col("Year") + 1).otherwise(F.col("Year")))
.withColumn("FiscalQuarter", F.concat(F.lit("FQ"), ((((m + 2) % 12) / 3).cast("int") + 1).cast("string")))
```

```sql
-- Part C verification (full script: snippets/verify_gold.sql)
SELECT COUNT(*), SUM(LineTotal), SUM(LineCost), SUM(LineMargin), COUNT(DISTINCT OrderID), SUM(Quantity) FROM dbo.gold_fact_sales;
```

```dax
Total Revenue = SUM ( gold_fact_sales[LineTotal] )
Total Cost = SUM ( gold_fact_sales[LineCost] )
Total Margin = SUM ( gold_fact_sales[LineMargin] )
Margin % = DIVIDE ( [Total Margin], [Total Revenue] )
Order Count = DISTINCTCOUNT ( gold_fact_sales[OrderID] )
Units Sold = SUM ( gold_fact_sales[Quantity] )
Revenue FYTD = TOTALYTD ( [Total Revenue], gold_dim_date[Date], "30/09" )
```

Checkpoint values:

| Checkpoint | Expected | Method |
|---|---|---|
| A | `bronze_sales` 169,502 rows; 10 CSV files in Files/bronze | row count of `sales_all.csv` |
| B | `silver_products` 343 rows, 7 categories, 331 non-null UnitCost | 361 raw rows − 18 duplicates; 13 `N/A` − 1 duplicate |
| C | fact 169,502 / revenue 50,613,219.96 / margin 23,292,778.06 / orders 108,695 / units 210,224; dims 343 / 40 / 24,000 / 1,826 (522 weekend days); FY2026 = 12,961,664.15 | `REFERENCE_NUMBERS.md` grand totals; pandas FY = year + 1 when month ≥ 10 |
| D1 | $50,613,219.96; 2025 = $11,815,659.61; Water Sports × 2025 = $4,634,831.55; 108,695 orders | `REFERENCE_NUMBERS.md` |
| D2 | *Direct query* lines only under DirectQuery only; identical totals | Performance Analyzer |
| D3 | framing in seconds vs Import refresh in minutes; both $50,613,219.96 | Refresh history (durations vary) |
| E | 2 activities succeeded; totals unchanged | pipeline Output pane |
| F | 4 answers; shortcut count 169,502 | see Part F |
| Stretch 2 | $50,613,309.20 and 169,503 after the insert | 50,613,219.96 + 89.24 (LineTotal of SO-100001-1) |
