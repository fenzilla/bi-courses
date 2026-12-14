# Module 02 knowledge check: Advanced Prep and automation

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains: Connect to and transform data; Publish and manage content).

1. Which of the following can a Creator do with a published flow on Tableau Cloud **without** the Data Management add-on?
   - A. Schedule it to run nightly
   - B. Run it once with Run Now
   - C. Chain it after another flow with a linked task
   - D. Receive failure emails for scheduled runs

2. **[TDA]** A flow reads `C:\data\L1-core\sales_all.csv` on an analyst's laptop. The same flow must read `\\srv\prod\L1-core\sales_all.csv` when it runs on Tableau Cloud, without editing the flow. What should the analyst do?
   - A. Publish two copies of the flow, one per path
   - B. Create a String parameter, insert it into the input step's file path, and set the parameter's value on the scheduled task
   - C. Use a wildcard union so both paths are matched
   - D. Replace the file input with a Custom SQL input

3. True or false: in a Tableau Prep flow, a parameter can be used in an input file path, in a filter calculation, and in an output file name.

4. **[TDA]** Incremental refresh is enabled on an input with `OrderDate` as the input field, and the output's write option is **Append to table**. The output currently holds rows up to 2026-10-31. A new file contains 40 rows dated 2026-11-01 to 2026-11-18 and 3 corrected rows dated 2026-10-15. How many rows does the next incremental run append?
   - A. 43
   - B. 40
   - C. 3
   - D. 0, because corrected rows force a full refresh

5. Which change does **not** by itself cause Prep to perform a full load instead of an incremental one?
   - A. The output file is missing
   - B. The user chooses Run Flow → Full refresh
   - C. A new file appears in the wildcard-union folder
   - D. It is the first run after incremental refresh was switched on

6. A wildcard-union input over `sales_*.csv` receives a new file in which the column `StoreID` is spelled `Store ID`. What happens when the flow runs?
   - A. The run fails with a schema error
   - B. The file is skipped because it does not match
   - C. Prep creates a separate `Store ID` field; rows from that file have a null `StoreID`, and the run succeeds
   - D. Prep automatically merges the two fields because the names are similar

7. **[TDA]** A Python script step's function adds the column `RFM Segment` and removes `Revenue`. Prep shows an error as soon as the step is configured. What is required to fix it?
   - A. Rename the function to `main`
   - B. Define `get_output_schema()` returning a DataFrame whose columns and `prep_*` types match what the function returns
   - C. Convert the step to an R script, because Python cannot change columns
   - D. Switch the output write option to Replace data

8. True or false: a published flow containing a TabPy script step can run on Prep Conductor only if the Tableau Cloud site has an Analytics Extension connection configured that can reach the TabPy server.

9. Which pairing of output type and write options is correct?
   - A. CSV: Create table, Append to table, Replace data
   - B. Published data source: Create table, Append to table, Replace data
   - C. Database table: Create table only
   - D. Tableau extract (.hyper): Replace data only

10. **Scenario.** Sam asks why Meridian should not simply rebuild the Prep flows as dbt models in the warehouse. Give a two-to-three sentence answer that names one thing Prep does better, one thing dbt does better, and where you would draw the line for Meridian.

11. **[TDA]** You must publish `web_sessions.hyper` to the Dev project from a nightly Python job and then trigger a refresh. Which sequence of tableauserverclient calls is correct?
    - A. `TSC.TableauAuth(user, password)` → `server.workbooks.publish()` → `server.datasources.refresh()`
    - B. `TSC.PersonalAccessTokenAuth(name, secret, site_id)` → `server.auth.sign_in()` → `server.datasources.publish(item, path, mode)` → `server.datasources.refresh(item)`
    - C. `TSC.PersonalAccessTokenAuth(name, secret)` → `server.datasources.refresh(item)` → `server.datasources.publish(item, path, mode)`
    - D. `server.flows.publish(item, path)` → `server.flow_runs.create()`

12. **Scenario.** A nightly incremental sales flow on Conductor has shown *Success* for ten days, yet Marcus reports no November store revenue on his dashboard. In two or three sentences, say which signal you check first, the most likely cause, and the check you add so this is caught automatically next time.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Publishing and Run Now need only a Creator licence; schedules, linked tasks and failure alerts on scheduled runs are Prep Conductor (Data Management). |
| 2 | B | Flow parameters are inserted into input paths from the Settings tab; Conductor stores a parameter value per scheduled task, so one published flow serves both environments. |
| 3 | True | Parameters work in input paths and table names, filters and calculations, and output names/paths (and published data source names). |
| 4 | B | Incremental refresh keeps only input rows whose field is strictly greater than MAX(OrderDate) already in the output; the October corrections are ignored, which is why restatements need a full refresh. |
| 5 | C | A new file matching the pattern is just more input rows; Prep still compares against the output's maximum. Missing output, an explicit Full refresh, or the first run all force a full load. |
| 6 | C | Wildcard unions match columns by name; a renamed column becomes a new mostly-null field and the original is null for that file. The run succeeds, which is the silent failure the null-count check exists for. |
| 7 | B | When a script changes columns or types, Prep requires `get_output_schema()` declaring every output column with `prep_string`, `prep_int`, `prep_decimal`, `prep_bool`, `prep_date` or `prep_datetime`. |
| 8 | True | Conductor runs the flow on the site; a `localhost` TabPy is invisible to it. The admin configures Settings → Extensions → Analytics Extensions with an HTTPS-reachable TabPy and credentials. |
| 9 | B | Published data sources support Create table, Append to table and Replace data; database tables support all three too; .hyper supports Create and Append; CSV has no Replace data option. |
| 10 | — | Model answer: Prep shows the data at every step in the profile pane and lands outputs directly as Hyper or published sources, which no code tool matches for the analyst-owned last mile. dbt runs inside the warehouse at warehouse scale, with declared tests that fail the run and git-native review, which Prep lacks. For Meridian: warehouse-scale conformance in dbt (or Fabric), the last mile into Tableau in Prep, and never the same logic in both. |
| 11 | B | PAT auth needs the site content URL; sign in; publish a `DatasourceItem` with a path and `PublishMode` (CreateNew / Overwrite / Append); then `datasources.refresh` returns a job. Workbooks and flows are different endpoints. |
| 12 | — | Model answer: Check Run History's rows written per output first; a Success with 0 rows appended every night means the new file never matched the input (wrong name such as `sales_2026_11.csv`, wrong folder, or dates not later than the output's maximum). Add a check that fails loudly: a null/row-count assertion in the flow or a tableauserverclient script that flags 0 new rows on a trading day, and make a named person read it. |
