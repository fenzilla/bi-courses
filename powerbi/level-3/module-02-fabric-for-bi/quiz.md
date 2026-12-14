# Module 02 knowledge check: Microsoft Fabric for the BI developer

Answer all questions, then check the key at the bottom. Questions marked **[DP-600]** are written in the style of the Microsoft Fabric Analytics Engineer exam (Implementing Analytics Solutions Using Microsoft Fabric).

1. Which statement best describes OneLake?
   - A. A separate storage account you create for each workspace
   - B. One logical data lake per tenant in which every workspace is a folder and every lakehouse or warehouse stores its tables
   - C. A cache layer in front of Azure SQL Database
   - D. The internal storage used only by Power BI dataflows

2. True or false: the SQL analytics endpoint of a lakehouse lets you run `UPDATE` statements against the Delta tables.

3. **[DP-600]** Lena's finance team writes T-SQL stored procedures with multi-table transactions and has no Spark skills. Which Fabric item should hold their nightly-maintained tables?
   - A. Lakehouse
   - B. Warehouse
   - C. Eventhouse (KQL database)
   - D. Dataflow Gen2

4. Which of the following is a difference between Dataflows Gen2 and Gen1?
   - A. Gen2 uses a different query language than Power Query M
   - B. Gen2 writes to a destination you choose, such as a lakehouse table, instead of Power BI's internal storage
   - C. Gen1 can run inside a Fabric data pipeline; Gen2 cannot
   - D. Gen2 cannot be refreshed on a schedule

5. In the PySpark line `df.write.format("delta").mode("overwrite").saveAsTable("gold_fact_sales")`, what does `saveAsTable` do that `save("Files/gold/fact")` would not?
   - A. Compresses the data
   - B. Registers the Delta table under Tables so the lakehouse explorer and SQL analytics endpoint can see it
   - C. Applies V-Order
   - D. Converts the DataFrame to CSV

6. True or false: in a medallion architecture, the bronze layer is where business rules such as `LineMargin = LineTotal − LineCost` are applied.

7. **[DP-600]** A Direct Lake semantic model returns correct totals, but every visual became slow after a developer added a view from the SQL analytics endpoint to the model. What is the most likely cause?
   - A. The capacity is paused
   - B. The Delta tables lost their transaction log
   - C. Queries fell back to DirectQuery because the view has no Delta files to read directly
   - D. The model needs to be downloaded to Desktop and refreshed

8. What is *framing* in a Direct Lake model?
   - A. Copying all rows from Delta into the model file
   - B. Recording which version of each Delta table the model reads; it moves no data and completes in seconds
   - C. Adding a border around visuals in the report
   - D. Splitting a table into partitions by date

9. **[DP-600]** You want a Direct Lake model to raise an error instead of silently falling back to DirectQuery when a guardrail is exceeded. Which model property and value do you set?
   - A. StorageMode = Import
   - B. DirectLakeBehavior = DirectLakeOnly
   - C. DirectLakeBehavior = DirectQueryOnly
   - D. IsHidden = true

10. Which statement about Fabric capacities is correct?
    - A. Capacity units are consumed only by Power BI reports, not by notebooks
    - B. Background operations such as scheduled notebooks are smoothed over 24 hours, so a nightly load rarely throttles morning reports
    - C. Any second above 100 percent usage rejects every request immediately
    - D. An F2 capacity has more compute than an F64

11. **[DP-600]** Finance users must read the `gold_*` tables of a lakehouse but must never see the raw files under `Files/bronze`. They have no role in the workspace. Which approach meets the requirement with least privilege?
    - A. Give them the Viewer workspace role
    - B. Give them the Contributor workspace role
    - C. Grant a OneLake data access role scoped to the gold tables (or share a second lakehouse that contains only shortcuts to the gold tables)
    - D. Share the lakehouse item with ReadAll permission

12. **Scenario.** Marcus wants store managers to see yesterday's sales by 7 a.m. The data engineer's notebook finishes writing `gold_fact_sales` at 3 a.m. Sam asks whether you need to schedule a semantic model refresh after the notebook, and whether Direct Lake or Import is the better fit. Answer in 2–3 sentences.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | OneLake is created once per tenant; workspaces are folders in it, and lakehouse and warehouse tables live there as Delta Parquet. |
| 2 | False | The endpoint is read-only T-SQL (SELECT, views, GRANT). Writes go through Spark, Dataflows Gen2 or pipelines. |
| 3 | B | Only the Warehouse offers full T-SQL DDL and DML with multi-table transactions; the lakehouse endpoint is read-only and the eventhouse is for KQL and streams. |
| 4 | B | Gen2 adds a Data destination step (Lakehouse, Warehouse, KQL DB, Azure SQL and more); the language is still M, Gen2 runs in pipelines, and both can be scheduled. |
| 5 | B | `saveAsTable` writes to Tables and registers the table in the metastore; `save` to a path writes Delta files that remain unregistered files. |
| 6 | False | Bronze is raw, as received. Business logic lives in silver (cleaning) and gold (star schema with derived columns such as LineMargin). |
| 7 | C | Views cannot be read directly from Parquet, so the engine falls back to DirectQuery against the SQL endpoint: correct results, slower queries. |
| 8 | B | Framing points the model at the current Delta version; the data is transcoded into memory on first use, not copied during framing. |
| 9 | B | DirectLakeOnly disables fallback so a guardrail breach surfaces as an error; DirectQueryOnly forces fallback (for testing); Automatic is the default. |
| 10 | B | All workloads share the capacity's CUs; interactive use is smoothed over a short window and background over 24 hours; throttling starts only after sustained overage; a larger F number means more CUs. |
| 11 | C | Workspace roles and ReadAll expose the whole lakehouse including Files; a OneLake data access role (or a shortcut-only lakehouse) restricts access to the gold tables. |
| 12 | — | Model answer: with Direct Lake no data-copying refresh is needed; the model frames to the new Delta version automatically (or via a seconds-long refresh you can add as the last pipeline step), so the 7 a.m. deadline is safe. Direct Lake fits because the data is already in Delta in the lakehouse and 169,502 rows are far inside every guardrail. Import would require a scheduled refresh after 3 a.m. and a second copy of the data; choose it only if you needed calculated columns or Power Query logic inside the model. |
