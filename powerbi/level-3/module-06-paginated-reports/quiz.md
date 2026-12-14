# Module 06 knowledge check: Paginated reports

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domains: *Visualize and analyze the data*, *Manage and secure Power BI*; paginated reports appear mainly as "choose the right report type" and "share and distribute" items).

1. **[PL-300]** Lena needs a monthly statement with a fixed layout, one page per store, emailed as a PDF to each store manager with only that manager's store. Which solution should you recommend?
   - A. An interactive report with a Store slicer and a standard report subscription
   - B. A paginated report with a Store parameter and a subscription per manager with the parameter value set
   - C. A dashboard with one tile pinned per store
   - D. Analyze in Excel with a PivotTable per store

2. True or false: a paginated report built in Power BI Report Builder stores its definition in an `.rdl` file, the same Report Definition Language used by SQL Server Reporting Services.

3. In a DAX dataset written in the Query Designer's design mode, what happens when you type `@Store` in the query and click OK?
   - A. Nothing; DAX does not support parameters
   - B. Report Builder creates a report parameter named Store and maps it in the dataset's Parameters tab
   - C. The query fails until you define a measure named Store
   - D. The value is read from the first row of a dataset named Store

4. Your P&L query groups by `Products[Category]` and every row shows the same Target of $19,609. Why?
   - A. The Target Revenue measure is defined with ALL()
   - B. SUMMARIZECOLUMNS cannot evaluate more than four measures
   - C. In the Meridian model only the `Category` bridge table filters Targets; `Products[Category]` has no path to it
   - D. The parameter mapping is missing

5. Which Report Builder control repeats a free-form area once per group instance, so that a text box, a nested matrix and a chart can be laid out together for each store?
   - A. Table
   - B. Matrix
   - C. List
   - D. Subreport

6. True or false: in Report Builder, conditional formatting is applied by writing an expression on a property such as `BackgroundColor`, and the expression language is Visual Basic, not DAX.

7. The total row of an Attainment column reads 670.6%. Which expression fixes the total cell?
   - A. `=Sum(Fields!Attainment.Value) / 7`
   - B. `=Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value)`
   - C. `=Avg(Fields!Attainment.Value)`
   - D. `=Fields!Attainment.Value`

8. **[PL-300]** A page header must display the store name, but the header is outside every dataset and `Fields!StoreName.Value` raises an error. Which expression works?
   - A. `=Fields!StoreName.Value` with the header's DataSetName set to StoreList
   - B. `=Lookup(Parameters!Store.Value, Fields!StoreID.Value, Fields!StoreName.Value, "StoreList")`
   - C. `=Globals!StoreName`
   - D. `=First(StoreName)`

9. Which statement about export formats is correct?
   - A. CSV honours page breaks and produces one file per page
   - B. Excel keeps numbers numeric, applies the Format strings, and turns each page break into a worksheet
   - C. PDF ignores page size and produces one long page
   - D. Word export is identical to PDF and cannot be edited

10. **[PL-300]** Sam asks which workspaces can host paginated reports and who can view them. Which statement matches the documentation?
    - A. Paginated reports require Premium capacity; Pro workspaces cannot contain them
    - B. Pro workspaces support paginated reports (since 2023); viewers there need a Pro licence, while free users can view on Premium P or Fabric F64+ capacity
    - C. Paginated reports are free for everyone in any workspace
    - D. Only PPU workspaces support paginated reports

11. Marcus, an Executive-role user, creates a subscription that sends the Store P&L to Kari Anderson, the Mountain regional manager. Which data does Kari receive?
    - A. Mountain stores only, because RLS uses the recipient's identity
    - B. Everything Marcus can see, because a subscription renders under the identity of the person who created it
    - C. Nothing; subscriptions are blocked on models with RLS
    - D. It depends on whether the attachment is PDF or Excel

12. **Scenario.** Priya wants the full `web_sessions` table (300,000 rows) "as a paginated report so we can export it to Excel every morning". What do you tell her, and what do you propose instead? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Fixed layout, print/PDF, per-recipient values and scheduled delivery are the paginated report's job; a paginated subscription stores parameter values per subscription. An interactive subscription sends one snapshot and cannot vary a slicer per recipient. |
| 2 | True | Report Builder edits RDL; Power BI paginated reports are the Reporting Services engine hosted in the service. |
| 3 | B | Any `@Name` in the query text becomes a query parameter mapped to `[@Name]` (= `Parameters!Name.Value`) and a report parameter is created. You then set its available values and defaults. |
| 4 | C | Filters flow through relationships. Targets relates to the `Category` bridge, not to Products, so grouping by `Products[Category]` leaves Targets filtered only by store and month. Group by `Category[Category]`. |
| 5 | C | A List is a tablix with one cell per group instance into which you place any items; group it on StoreID with a page break per group for one page per store. A Subreport embeds another report. |
| 6 | True | Nearly every property accepts a VB expression (`=IIF(...)`); there is no separate conditional-formatting dialog. |
| 7 | B | Ratios must be recomputed over the totals: sum of revenue divided by sum of target. Summing or averaging per-row percentages is wrong; D would show only the last row's value. |
| 8 | B | `Lookup` joins the parameter value to another dataset and can be used in headers and footers. Headers have no DataSetName; `Globals` has no StoreName; `First` needs a scope argument such as `First(Fields!StoreName.Value, "StoreList")`, which would return the first store, not the selected one. |
| 9 | B | Excel is a data-plus-layout renderer. CSV and XML ignore layout entirely; PDF, Word and PowerPoint honour page layout; Word output is editable. |
| 10 | B | Pro workspaces gained paginated report support in 2023; licensing for viewers follows the workspace: Pro per viewer, or free viewers on P SKUs and Fabric F64 and above. Always confirm against the current Microsoft Learn requirements page. |
| 11 | B | Scheduled subscriptions run as their owner, and the rendered file carries no security. Recipients should subscribe themselves when RLS matters. |
| 12 | — | Model answer: a paginated report renders the whole report server-side before delivery, so 300,000 rows is thousands of pages, likely to hit the semantic-model row limit or the render/attachment limits, and it is really a data extract, not a report. Propose a Fabric Lakehouse/Warehouse table or dataflow she can query from Excel (or a notebook export to OneLake/CSV), and reserve the paginated report for the formatted summary. |
