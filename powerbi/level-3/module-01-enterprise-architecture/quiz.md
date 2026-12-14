# Module 01 knowledge check: Enterprise architecture and composite models

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the *Model the data* and *Deploy and maintain assets* domains of that exam; questions marked **[DP-600]** follow the *Implement and manage semantic models* domain of the Fabric Analytics Engineer exam.

1. In the file-based reference architecture (files → dataflows → shared semantic model → thin reports), what is the main purpose of the dataflow layer?
   - A. To render the visuals faster
   - B. To clean and shape data once so several semantic models reuse the result instead of each repeating the Power Query work
   - C. To replace the semantic model
   - D. To apply row-level security

2. True or false: A table in **Dual** storage mode is stored in memory *and* can be queried at the source, so the engine can use whichever side matches the rest of the query.

3. **[PL-300]** Priya needs web-session counts by day, device and channel in under a second, but SessionID-level drill-through must still work on 300,000 rows that grow every month. Which design meets both requirements with the least refresh cost?
   - A. Import everything and schedule hourly refresh
   - B. DirectQuery everything and add indexes
   - C. Keep WebSessions in DirectQuery, add an Import aggregation table at day × device × channel grain registered with Manage aggregations, and set the small dimensions to Dual
   - D. Two separate models, one Import and one DirectQuery, with a report over each

4. Which statement about user-defined aggregations is correct?
   - A. Measures must reference the aggregation table so that it is used
   - B. The detail table must be in DirectQuery mode and the aggregation table is hidden after it is configured
   - C. The aggregation table must be in DirectQuery mode
   - D. Aggregations work only with Direct Lake

5. **[DP-600]** You are reviewing the Server Timings trace of a query in DAX Studio. Which evidence shows that the query *missed* the aggregation table?
   - A. A RewriteAttempted event with `matchingResult: attemptFailed` followed by a storage-engine event of class SQL
   - B. A RewriteAttempted event with `matchingResult: matchFound`
   - C. A single VertiPaq Scan event
   - D. An FE time of zero

6. True or false: Switching a table from DirectQuery to Import in Power BI Desktop is reversible; you can switch it back to DirectQuery later from the Properties pane.

7. **[PL-300]** A report author connects live to the certified semantic model and clicks **Make changes to this model** to add a local Excel table. Which statements are true? (choose the best answer)
   - A. The file now contains a full copy of the certified model's data
   - B. The remote tables remain in the published model, relationships from the local table to remote tables are limited, and the author needs Build permission on the source model
   - C. The RLS roles of the certified model no longer apply
   - D. The local table is automatically published back into the certified model

8. Which DirectQuery design rule is the odd one out, because it *reduces* correctness risk rather than improving performance?
   - A. Relate tables on integer keys
   - B. Avoid complex calculated columns on DirectQuery tables
   - C. Tick "Assume referential integrity" only when the source guarantees it, because it turns the join into an INNER JOIN and drops orphan rows
   - D. Limit the number of visuals per page and enable query reduction options

9. **[DP-600]** Which statement about the **Large semantic model storage format** is correct?
   - A. It makes every DAX query faster by compressing columns further
   - B. It requires Premium, Premium Per User or Fabric capacity, removes the 10 GB per-model limit in favour of the capacity's memory, and the model can no longer be downloaded as a pbix
   - C. It is on by default for Pro workspaces
   - D. It converts the model to DirectQuery

10. In a chained composite model (a composite model built over a Power BI semantic model that is itself used as a source), what is the maximum chain length?
    - A. Two
    - B. Three
    - C. Five
    - D. Unlimited, as long as every hop is Certified

11. **Scenario.** Sam proposes one workspace named `Meridian` holding every semantic model, report and dataflow for Dev, Test and Prod, "so people can find things". Which topology would you propose instead, and what would you name the workspaces? (3–4 sentences)

12. **Scenario.** Tomás wants to combine the certified Meridian model with a 60-row supplier spreadsheet for one analysis next week, and asks whether he should request a composite model, a change to the shared model, or something else. Dana asks separately whether the executive report should become a composite model so it is "always live". Answer both. (3–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Dataflows (Gen1 or Gen2) centralise reusable Power Query logic; the models downstream consume clean tables instead of each re-cleaning the files. |
| 2 | True | Dual keeps an in-memory copy for queries that stay in the Import source group and lets the engine push the table to the source when the query also touches DirectQuery tables. |
| 3 | C | This is the aggregation pattern: hits answered in memory, misses pushed to the source, Dual dimensions join either way; refresh only reloads 11,858 aggregated rows. |
| 4 | B | Manage aggregations requires a DirectQuery detail table; measures reference the detail table and the engine redirects to the (hidden) aggregation table automatically. The aggregation table is Import (or DirectQuery, but Import is the point). |
| 5 | A | `attemptFailed` means no aggregation could answer the query; the SQL event is the DirectQuery statement sent to the source. `matchFound` plus a Scan is a hit. |
| 6 | False | DirectQuery → Import is one-way; Desktop warns before you confirm. |
| 7 | B | The file becomes a DirectQuery connection to the semantic model (remote tables) plus local Import tables; cross-source relationships are limited; Build permission on the source is required; RLS from the source still applies to the remote tables, but the local table is unprotected unless you add roles. |
| 8 | C | A, B and D are performance rules. Assume referential integrity is a correctness promise: rows without a matching dimension key vanish from totals if it is wrong. |
| 9 | B | It is a storage format for capacity-backed workspaces; it does not change query speed or storage mode and blocks pbix download. |
| 10 | B | Chaining is limited to three semantic models deep; each hop adds latency and a dependency. |
| 11 | — | Model answer: separate workspaces per domain and per stage: `Meridian Analytics (Dev)`, `(Test)`, `(Prod)` connected by a deployment pipeline, with shared semantic models and dataflows in a `Meridian Data (Prod)` workspace that report workspaces live-connect to. Prod is read-mostly with few members; Dev is where people build. Discoverability comes from endorsement, the OneLake catalog and naming, not from putting everything in one folder. |
| 12 | — | Model answer: Tomás should build a thin report, click Make changes to this model and add the 60-row spreadsheet as a local table (a one-off, next week, personal). If the supplier data turns out to matter, request it in the shared model. Dana's report should **not** become a composite: the executive model is Import for a reason (calculation groups, sub-second visuals, no load on sources), "always live" is a freshness requirement answered by a refresh schedule or, for web sessions, by the DirectQuery table behind the aggregation, not by converting the whole report. Composite models add limited relationships, security prompts and dependency on a running source. |
