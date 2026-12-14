# Module 01 knowledge check: Enterprise data architecture

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam; questions marked **[Tableau Server/Cloud admin]** follow the style of the Tableau Server Certified Associate / Cloud administration objectives.

1. In Meridian's reference architecture, which layer is responsible for conforming keys and date formats from the store POS files and the e-commerce database?
   - A. Source systems
   - B. Prep / ELT
   - C. Published data sources
   - D. Certified workbooks

2. True or false: a data source filter defined on a published data source can be removed by the author of a workbook that connects to it.

3. **[TDA]** You configure an extract with incremental refresh, identifying new rows by `Order Date`. A correction arrives for an order dated three months ago. What happens on the next incremental refresh?
   - A. The corrected row replaces the old one
   - B. The corrected row is appended as a duplicate
   - C. The corrected row is ignored; only rows with an Order Date later than the stored maximum are added
   - D. The refresh fails because the column is not unique

4. Which Extract Data settings are **not** available when Data Storage is set to Physical Tables? (Choose the best answer.)
   - A. Hiding unused fields
   - B. Extract filters, aggregation and incremental refresh
   - C. Default number formats
   - D. Publishing to Tableau Cloud

5. **[Tableau Server/Cloud admin]** Meridian's Sales extract is built from CSV files on an analyst's laptop and published to Tableau Cloud. The analyst sets a nightly refresh schedule on the site. What will happen?
   - A. The refresh runs on Tableau Cloud and reads the laptop over HTTPS
   - B. The refresh cannot run; Tableau Cloud needs Tableau Bridge (or the files moved to a cloud drive or database) to reach the data
   - C. The refresh runs but produces an empty extract
   - D. The refresh converts the connection to live

6. Sam wants Sales, Returns and Inventory data sources, all on the same database, to apply one regional row-level rule that no analyst can remove. Which design does this once?
   - A. A manual user filter in each workbook
   - B. A `USERNAME()` data source filter on each of the three data sources
   - C. A virtual connection with one data policy, with the three data sources built on it
   - D. Three projects, one per region, with locked permissions

7. In a data policy condition, `[Store Region]` is a *policy column*. What is a policy column?
   - A. A column of the entitlement table
   - B. A name that maps to a column in each table the policy protects, so one condition can filter them all
   - C. A hidden calculated field in the published data source
   - D. The column Tableau uses to identify new rows for incremental refresh

8. True or false: Tableau Catalog lineage, data quality warnings and virtual connections all require the Data Management add-on, but certification of a data source does not.

9. **[TDA]** A Creator connects to `Meridian Sales (Certified)` and hovers the `Revenue` field. A tooltip explains its grain and formula. Where was that text set?
   - A. In the data source description on the site
   - B. In the certification note
   - C. In Desktop, Default Properties → Comment on the field
   - D. In a data quality warning with high visibility

10. **[Tableau Server/Cloud admin]** You publish a new revision of a certified data source and later discover it dropped a field. Which feature returns the previous version with the least work?
    - A. Delete the data source and republish from the `.twbx`
    - B. Revision History on the data source page → Restore
    - C. Content Migration Tool
    - D. Re-run the extract refresh

11. **Scenario.** Tomás asks you to rename `Line Total` to `Revenue` in the certified source "this afternoon". Describe the three things you do before republishing and why. (2–3 sentences)

12. **Scenario.** Priya's team builds a quick Saturday analysis of promo codes that only she will see, and separately a web-sessions model that four analysts will build dashboards on. For each, should the data source be embedded in the workbook or published, and why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Prep / ELT conforms and cleans before anything is published; published sources and workbooks should never redo that work. |
| 2 | False | Data source filters travel with the published source and are enforced for every connected workbook; authors cannot remove them. |
| 3 | C | Incremental refresh appends rows whose new-rows column exceeds the stored maximum; it never sees updates to old rows, which is why a periodic full refresh is scheduled. |
| 4 | B | Physical Tables storage stores each joined table separately and disables extract filters, aggregation, row limits and incremental refresh; use Logical Tables for those. |
| 5 | B | Tableau Cloud cannot reach a laptop or file share; refreshes from such sources need a Bridge client (pool) or the data moved somewhere Cloud can connect. |
| 6 | C | A data policy on a virtual connection applies to every data source and workbook built on the connection; the other options are per-workbook, per-source or not row-level at all. |
| 7 | B | A policy column is a single name mapped to the matching column in each protected table (Sales.Region and Stores.Region), referenced in the condition. |
| 8 | True | Lineage, quality warnings and virtual connections are Data Management features; certification is a core feature set by project leaders or administrators. |
| 9 | C | Field comments are set per field under Default Properties in Desktop and surface as tooltips in Desktop and web authoring. |
| 10 | B | Revision History previews and restores an earlier revision of a published data source; the restore becomes the newest revision. |
| 11 | — | Model answer: run impact analysis on the Lineage tab (or Connected Workbooks) to see which workbooks, sheets and owners use Line Total; set a data quality warning (Under maintenance) and notify the owners from the lineage panel; then make the change as a release (rename, update the comment, republish as a new revision) and verify the key dashboards before clearing the warning. Revision history is the rollback if something breaks. |
| 12 | — | Model answer: the Saturday promo analysis is a personal, one-off exploration, so embedding it in the workbook is fine; nothing else depends on it. The web-sessions model will be shared by four analysts, so publish it once: one extract and refresh, one security rule, lineage for changes, and no four copies of the model drifting apart. |
