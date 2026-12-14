# Module 03 knowledge check: Incremental refresh and advanced Power Query

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domain: *Prepare the data* and *Model the data*); questions marked **[DP-600]** follow the Fabric Analytics Engineer exam (domain: *Implement and manage semantic models*).

1. Which combination is **required** before the Incremental refresh dialog will let you configure a policy on a table?
   - A. A Premium or Fabric capacity and a date table marked as such
   - B. Two Date/Time parameters named exactly `RangeStart` and `RangeEnd`, and a filter on the table that references them
   - C. A `LastModified` column and a gateway
   - D. A DirectQuery source and the real-time option switched on

2. True or false: when a source cannot fold the `RangeStart`/`RangeEnd` filter, Power BI refuses to apply the incremental refresh policy.

3. **[PL-300]** A policy is configured as archive 5 years, incrementally refresh 1 month, and "Only refresh complete month" is **off**. The scheduled refresh runs on 19 November 2026. Which partition(s) are reloaded?
   - A. October and November 2026
   - B. November 2026 only
   - C. Every month from November 2021 onward
   - D. The last 30 days as a single rolling partition

4. Why does the lab filter `[OrderDate] >= RangeStart and [OrderDate] < RangeEnd` with `>=` on one side and `<` on the other?
   - A. Because M does not support `<=` on Date/Time values
   - B. So that a row stamped exactly on a boundary belongs to exactly one partition
   - C. Because the policy dialog rejects filters that use `<=`
   - D. To exclude the current day from the refresh

5. **[PL-300]** You enable **Detect data changes** and choose a column. Which statement about that column is correct?
   - A. It must be of type Date/Time, and the service compares its MAX within each refresh-window partition with the value stored at the last refresh
   - B. It must be the same column used in the `RangeStart`/`RangeEnd` filter
   - C. It must be a text column containing a hash of the row
   - D. It is removed from the model automatically after refresh

6. Sam publishes a 400-million-row table with a 7-year archive and the first refresh times out. Which approach does the lecture recommend?
   - A. Shorten the archive to 1 year and ask the business to live with it
   - B. Over the XMLA endpoint, apply the refresh policy to create empty partitions, then refresh partitions one at a time (TMSL or the enhanced refresh API)
   - C. Convert the table to DirectQuery for the first week, then switch back
   - D. Publish from a machine with more memory

7. True or false: the real-time DirectQuery partition of a hybrid table is available in a Pro workspace.

8. **[DP-600]** A semantic model imports from a Dataflow Gen2 that has incremental refresh configured. Which statement is correct?
   - A. The semantic model inherits the dataflow's incremental refresh policy automatically
   - B. The semantic model still performs a full load of the dataflow output unless it has its own incremental refresh policy
   - C. Incremental refresh cannot be configured on a model that reads from a dataflow
   - D. Dataflow incremental refresh requires the model to be in DirectQuery mode

9. In M, why does a recursive function call itself as `@fnFactorial(n - 1)` rather than `fnFactorial(n - 1)`?
   - A. `@` makes the call asynchronous
   - B. Inside a `let`, an identifier is not in scope within its own definition; `@` refers to the enclosing scope
   - C. `@` suppresses errors in the recursive branch
   - D. `@` is required for any function with a numeric parameter

10. **Scenario.** Priya's team sends you `page_1.json` to `page_5.json` from the store-events API. Page 4 has no `Attendees` field and page 5 adds a `Sponsor` field. You will `Table.Combine` the pages. What do you do to each page before combining, and why? (2–3 sentences)

11. **[DP-600]** A query calls `Web.Contents("https://api.example.com/events?page=" & Text.From(n))` inside `List.Generate`. In Desktop it returns all pages. After publishing, scheduled refresh cannot be enabled. What is the correct fix?
    - A. Add a gateway and map the web source to it
    - B. Call `Web.Contents("https://api.example.com", [RelativePath = "events", Query = [page = Text.From(n)]])` so the base URL is static
    - C. Replace `List.Generate` with recursion using `@`
    - D. Set the privacy level of the source to Public

12. **Scenario.** Sam wants Sales refreshed only after the warehouse load finishes, specific partitions reloaded on demand, two automatic retries, and an email when it ultimately fails. Describe the setup in 2–3 sentences, naming the API or Fabric feature for each requirement.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The dialog is enabled only when `RangeStart` and `RangeEnd` exist as Date/Time parameters and the table's query filters on them; no capacity, gateway or special column is required for the basic policy. |
| 2 | False | Desktop shows a warning (*Unable to confirm if the M query can be folded*) and lets you continue; every partition then reads the full source and filters locally, which is slower, not blocked. |
| 3 | B | With a 1-month refresh window and complete-months off, the window is the current month, November 2026. October 2026 is already an archived partition and is reloaded only if detect data changes says so. |
| 4 | B | Half-open intervals tile the timeline with no gaps and no overlaps, so a row on a partition boundary is counted once. M supports `<=`; the dialog does not inspect operators. |
| 5 | A | The service runs a MAX over the column within each partition in the refresh window and reloads the partition only if the maximum changed; the column must be Date/Time and should ideally be a last-modified timestamp distinct from the filter column. |
| 6 | B | The bootstrap technique from the lecture: Apply Refresh Policy creates partitions without data; then TMSL `refresh` commands or the enhanced refresh API load them individually, each within the timeout. |
| 7 | False | Hybrid tables (the "Get the latest data in real time with DirectQuery" option) require Premium, Premium Per User or Fabric capacity. |
| 8 | B | A dataflow's policy governs the dataflow's own refresh; a model importing from it reads the whole output unless the model has its own policy (which can fold against dataflow storage). |
| 9 | B | `@` is the scoping operator: within a `let`, the name being defined is not yet visible to its own expression, so recursion needs `@` to reach the outer scope. |
| 10 | — | Model answer: select a fixed schema on every page with `Table.SelectColumns(page, schema, MissingField.UseNull)` before `Table.Combine`. It adds `Attendees` as null on page 4 instead of erroring and drops the unexpected `Sponsor` on page 5, so the combined table always has the same columns; then set types once after the combine, because combining mixed types yields `any`. |
| 11 | B | The service resolves data sources statically before refresh; a concatenated URL is a dynamic data source and cannot be validated. Moving the varying parts into `RelativePath` and `Query` keeps one static base URL while sending the identical request. |
| 12 | — | Model answer: trigger refresh as a step after the load, with a Fabric data pipeline *Semantic model refresh* activity (or a REST call from the orchestrator) instead of a fixed schedule; use the enhanced refresh API (POST `.../refreshes` with a body) to name the `Sales` partitions and set `retryCount = 2`; poll the refresh status until `Completed` or `Failed`; configure refresh failure notification contacts on the semantic model (and the pipeline's failure path) to email Sam. |
