# Lab 06: The Meridian Store P&L (paginated report)

**Course:** Power BI · Level 3 · Module 06
**Time:** 90 minutes (Parts A–C ≈ 55 min; Parts D–F ≈ 35 min; stretch goals extra)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Every store manager should get a one-page P&L for their store on the first working day of the month: revenue, cost, margin, target and attainment by category, colour-coded, as a PDF in their inbox. The numbers must match the executive report exactly."
**You will build:** a paginated report `Meridian-Store-PnL.rdl` on the published **Meridian Enterprise Model** with Store and Month parameters, a formatted matrix with conditional colours, header and footer; exported to PDF and Excel; published; two subscriptions; embedded in the executive report as a paginated report visual; and a row-level security test.
**Start from:** the items Module 05 Part H published to **Meridian Analytics (Dev)**: the semantic model **Meridian Enterprise Model** (from `Meridian-L3-M05.pbip`) and the thin report **Meridian Executive** (`Meridian-Executive.pbix`). No `.pbip` is opened or changed in this lab (or see *Rejoining* below)
**Save as:** `Meridian-Store-PnL.rdl` (local file) and the published report **Meridian Store P&L**

## Before you start

- Software: **Power BI Report Builder** (free; Part A step 1 installs it). Power BI Desktop for Part E.
- Workspace: the Fabric trial / Pro / PPU workspace holding **Meridian Enterprise Model**. Parts D–F need it; Parts A–C only need read access to the model.
- Files: no CSVs are loaded in this lab; everything is read from the semantic model. Expected values below were computed from `shared-data/data/L1-core/sales_all.csv`, `products.csv` and `shared-data/data/L2-analyst/targets_monthly.csv` (method stated at each checkpoint).
- Snippets: `snippets/datasets.dax` (every DAX query), `snippets/expressions.txt` (every expression), `snippets/Meridian-Store-PnL.rdl` (a skeleton to rejoin from).
- Concepts from the lecture this lab exercises, in order: interactive vs paginated ("Interactive vs paginated reports", "Classic paginated use cases"); Report Builder tour and data sources ("Power BI Report Builder tour", "Data sources a paginated report can read"); DAX datasets and parameters ("A DAX dataset with parameters", "Parameters: from prompt to query", "Demo: a parameterised dataset on the Meridian model"); tablix, groups and totals ("The tablix family", "Groups, totals, sorting and filters"); expressions and conditional formatting ("Expressions: Visual Basic, one line at a time", "Conditional formatting is just an expression on a property"); page setup ("Page setup for print"); exports ("Export formats and what changes"); publishing and subscriptions ("Publishing requirements, as documented in 2026", "Subscriptions with parameter values"); the paginated report visual ("The paginated report visual inside a Power BI report"); RLS ("Row-level security on a semantic-model-backed paginated report").

### Rejoining if you don't have the previous file

You need a published semantic model that has the tables `Stores`, `Dates` (with `YearMonth` text column), `Category` (the one-column bridge table from Level 2 Module 01) and `Targets`, and the measures **Total Revenue**, **Total Cost**, **Gross Margin**, **Target Revenue** and **Attainment %**. Any Level 3 project (`Meridian-L3-M05.pbip` ideally, otherwise `Meridian-L2-Capstone.pbip` from the starter, or any Level 2 file from Module 01 onward) has all of them: open it in Desktop, **Home → Publish** to **Meridian Analytics (Dev)**, then in the Service rename the semantic model to **Meridian Enterprise Model** (More options → Settings → name). If you also lack the executive report for Part E, follow Module 05 Part H steps 69–70 (a one-page thin report saved as `Meridian-Executive.pbix` and published as **Meridian Executive**); it takes five minutes.

If you fall behind in Parts A–B, open `snippets/Meridian-Store-PnL.rdl` in Report Builder and re-point its data source at your model (**Report Data → Data Sources → MeridianEnterpriseModel → right-click → Data Source Properties → Build**). It contains the two datasets, both parameters, and the finished matrix.

---

## Part A: Report Builder, data source, datasets and parameters (≈25 min)

### A1. Install and open Report Builder

1. Download **Microsoft Power BI Report Builder** from the Microsoft Download Center (search "Power BI Report Builder download"; it is a free `.msi`). Install with the defaults. It is a separate program from Power BI Desktop.
2. Open **Power BI Report Builder**. On the start screen choose **Blank Report**. If the start screen does not appear, **File → New → Blank Report**.
3. **View** tab: make sure **Report Data**, **Properties**, **Grouping** (the Row Groups / Column Groups panes) and **Ruler** are ticked.
4. **File → Save As**, name the file `Meridian-Store-PnL.rdl` in your module folder. Save often; Report Builder has no autosave.

> 📷 _Screenshot: Report Builder with an empty design surface, Report Data pane on the left showing Built-in Fields, Parameters, Images, Data Sources, Data Sets._

### A2. Data source: the published semantic model

5. In the **Report Data** pane, right-click **Data Sources → Add Power BI Semantic Model Connection** (older builds: **Add Data Source → Power BI Dataset**). If prompted, sign in with the account that can see your workspace.
6. In the picker, select your workspace and **Meridian Enterprise Model**, then **Select**. A data source appears under Data Sources; rename it `MeridianEnterpriseModel` (right-click → **Data Source Properties → Name**) so expressions and the skeleton file match.

### A3. Dataset `StoreList`

7. Right-click **Datasets → Add Dataset**. Name: `StoreList`. Choose **Use a dataset embedded in my report**, Data source: `MeridianEnterpriseModel`. Click **Query Designer**.
8. The Query Designer opens in drag-and-drop mode. Click the **design mode** toolbar button (the icon with a pencil, tooltip *Design Mode*) to get a text editor and paste:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Stores[StoreID],
    Stores[StoreName],
    Stores[Region]
)
ORDER BY Stores[StoreID]
```

9. Click the **!** (Run) button on the designer toolbar. 40 rows appear (39 stores plus WEB). Click **OK**, then **OK** again in Dataset Properties. Expand StoreList in Report Data: three fields, **StoreID**, **StoreName**, **Region**.

### A4. Dataset `MonthList`

10. **Datasets → Add Dataset**, name `MonthList`, same data source, **Query Designer → design mode**, paste, run, OK:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Dates[YearMonth],
    FILTER ( VALUES ( Dates[Date] ), Dates[Date] <= DATE ( 2026, 10, 31 ) )
)
ORDER BY Dates[YearMonth] DESC
```

   58 rows, 2026-10 first. The filter stops the list at the last month with sales; the Dates table runs to December 2026.

### A5. Dataset `PnL` with two parameters

11. **Datasets → Add Dataset**, name `PnL`, same data source, **Query Designer → design mode**, paste:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Category[Category],
    FILTER ( VALUES ( Stores[StoreID] ), Stores[StoreID] = @Store ),
    FILTER ( VALUES ( Dates[YearMonth] ), Dates[YearMonth] = @YearMonth ),
    "Revenue",    [Total Revenue],
    "Cost",       [Total Cost],
    "Margin",     [Gross Margin],
    "Target",     [Target Revenue],
    "Attainment", [Attainment %]
)
ORDER BY Category[Category]
```

   **Why `Category[Category]` and not `Products[Category]`:** in the Meridian model only the `Category` bridge table has a relationship to `Targets`. Grouping by `Products[Category]` would split Revenue correctly but put the whole store-month target (**$19,609** for Seattle, December 2025) on every row, and Attainment would be wrong everywhere. This is the Level 2 Module 01 trap again, in a different tool.

12. Click **!** to run. The designer prompts for the two parameters because the query contains `@Store` and `@YearMonth`: enter `S001` and `2025-12`, run, and seven category rows appear. Click **OK**.
13. Back in **Dataset Properties**, open the **Parameters** tab. Report Builder has created two query-parameter mappings:

   | Parameter Name | Parameter Value |
   |---|---|
   | `Store` | `[@Store]` |
   | `YearMonth` | `[@YearMonth]` |

   `[@Store]` is the Report Builder shorthand for `=Parameters!Store.Value`. Do not change these. Click **OK**. Under **Parameters** in Report Data two report parameters now exist, **Store** and **YearMonth**.

> 📷 _Screenshot: Dataset Properties → Parameters tab showing Store → [@Store] and YearMonth → [@YearMonth]._

### A6. Configure the parameters

14. Right-click **Parameters → Store → Parameter Properties**.
    - **General**: Prompt `Store`, Data type **Text**, leave *Allow multiple values* unticked.
    - **Available Values**: **Get values from a query**; Dataset `StoreList`, Value field `StoreID`, Label field `StoreName`.
    - **Default Values**: **Specify values → Add**, type `S001`. Click **OK**.
15. Right-click **Parameters → YearMonth → Parameter Properties**.
    - **General**: Prompt `Month (YYYY-MM)`, Data type **Text**.
    - **Available Values**: **Get values from a query**; Dataset `MonthList`, Value field `YearMonth`, Label field `YearMonth`.
    - **Default Values**: **Specify values → Add**, type `2025-12`. Click **OK**.
16. Right-click **PnL → Dataset Properties → Query → Query Designer** and run the query again. Because both parameters now have defaults, no prompt appears and the seven Seattle rows load immediately. **OK**, **OK**, **Save**.

> ✅ **Checkpoint A:** The `PnL` dataset preview for the defaults (S001, 2025-12) returns **7 rows**. Apparel shows Revenue **4778.76**, Target **4429** and Attainment **1.0790** (rounded). `StoreList` returns **40** rows and `MonthList` **58**. Method for the expected values: pandas over `sales_all.csv` joined to `products.csv`, filtered to `StoreID = "S001"` and `OrderDate` in December 2025, SUM of LineTotal and LineCost by Category; targets = `targets_monthly.csv` rows for S001, 2025, month 12; attainment = revenue ÷ target.

## Part B: The matrix, formatting, header and footer (≈30 min)

### B1. Insert the matrix

17. **Insert → Matrix → Insert Matrix** (not the wizard), then click on the design surface near the top left of the body. An empty matrix with *Rows*, *Columns*, *Data* placeholders appears.
18. Drag `PnL → Category` from Report Data onto the **Rows** cell. Drag `Revenue` onto the **Data** cell. A row group **Category** appears in the Row Groups pane; a column group **ColumnGroup** appears in Column Groups.
19. We want fixed measure columns, not a data-driven column group. In the **Column Groups** pane, right-click **ColumnGroup → Delete Group → Delete group only**. The column header row stays.
20. Add the other measures: right-click the **Revenue** data cell → **Insert Column → Right**, and in the new cell click the small field-picker icon and choose **Cost**. Repeat for **Margin**, **Target**, **Attainment**, in that order. Type the header texts `Revenue`, `Cost`, `Margin`, `Target`, `Attainment` into the header row and `Category` into the top-left cell.
21. Click **Run** (Home tab). The parameter bar shows *Store: Meridian Seattle* and *Month (YYYY-MM): 2025-12* and seven unformatted rows. Click **Design** to return.

> 📷 _Screenshot: preview with the parameter bar and the seven raw rows, Attainment displayed as decimals such as 1.07897._

### B2. Totals and formats

22. In the **Row Groups** pane, right-click the **Category** group → **Add Total → After**. A *Total* row appears with `=Sum(Fields!Revenue.Value)` and friends. Read the Attainment total: it is `=Sum(Fields!Attainment.Value)`, which adds seven percentages.
23. Click the Attainment total cell, and in the **Properties** pane set **Value** to the ratio of sums (or right-click → **Expression**):

```vb
=IIF(Sum(Fields!Target.Value) = 0, 0, Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value))
```

24. Select the five Revenue, Cost, Margin, Target cells plus their totals (Ctrl-click). In **Properties → Number → Format** type:

```text
$#,##0
```

25. Select the Attainment cell and its total; **Format**:

```text
0.0%
```

26. Select all numeric cells and set **Alignment → TextAlign** to **Right**. Select the header row and total row and set **Font → FontWeight** to **Bold**. Optional: header **Fill → BackgroundColor** `#1F3A5F` with **Font → Color** `White`.
27. **Run**. Seattle's December 2025 P&L now reads as currency and percentages.

> ✅ **Checkpoint B1:** With the default parameters the matrix shows (computed by the method in Checkpoint A; formats applied):
>
> | Category | Revenue | Cost | Margin | Target | Attainment |
> |---|---|---|---|---|---|
> | Accessories | $1,606 | $860 | $746 | $1,806 | 88.9% |
> | Apparel | $4,779 | $2,449 | $2,329 | $4,429 | 107.9% |
> | Camping | $3,042 | $1,615 | $1,427 | $2,936 | 103.6% |
> | Climbing | $2,817 | $1,547 | $1,269 | $2,911 | 96.8% |
> | Footwear | $2,591 | $1,374 | $1,218 | $2,910 | 89.1% |
> | Hiking | $1,099 | $653 | $445 | $1,281 | 85.8% |
> | Water Sports | $3,290 | $1,543 | $1,747 | $3,336 | 98.6% |
> | **Total** | **$19,223** | **$10,041** | **$9,182** | **$19,609** | **98.0%** |
>
> Unrounded: revenue 19,222.81; cost 10,041.02; margin 9,181.79; attainment 0.9803. If the Total attainment reads **670.6%**, step 23 was skipped (the seven ratios sum to 6.706). If every Target cell reads $19,609, the query groups by `Products[Category]`.

### B3. Conditional formatting

28. Click the Attainment **data** cell (not the total). **Properties → Fill → BackgroundColor → Expression** (choose *Expression* from the dropdown) and paste:

```vb
=IIF(Fields!Attainment.Value >= 0.95, "LightGreen", IIF(Fields!Attainment.Value >= 0.85, "Khaki", "LightCoral"))
```

29. Click the Attainment **total** cell and give its BackgroundColor the same logic over sums:

```vb
=IIF(Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value) >= 0.95, "LightGreen", IIF(Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value) >= 0.85, "Khaki", "LightCoral"))
```

30. **Run**. Seattle shows four green cells (Apparel, Camping, Climbing, Water Sports) and three khaki (Accessories, Footwear, Hiking); the total is green. Now change the Store parameter to **Meridian Colorado Springs** (S015) and click **View Report**.

> ✅ **Checkpoint B2:** Colorado Springs, December 2025, shows all three colours: Climbing **85.0%** is LightCoral (0.8498 is just under 0.85), Apparel **89.0%** is Khaki, and Accessories, Camping, Footwear, Hiking and Water Sports are LightGreen. Total revenue **$24,834** against target **$25,341**, attainment **98.0%**. Same method as Checkpoint A for S015.

### B4. Page header and footer

31. **Insert → Header → Add Header**. A page header band appears above the body. **Insert → Text Box**, draw it across the top of the header, right-click → **Expression**:

```vb
="Meridian Outfitters - Store P&L: " & Lookup(Parameters!Store.Value, Fields!StoreID.Value, Fields!StoreName.Value, "StoreList")
```

    `Lookup` finds the row of `StoreList` whose StoreID equals the parameter and returns its StoreName; a header cannot use `Fields!` on its own because it is outside every dataset. (`=Parameters!Store.Label` gives the same text because the parameter's label field is StoreName; the Lookup version also lets you fetch Region.) Set **FontSize** 14pt, **FontWeight** Bold.
32. A second text box under it:

```vb
="Month: " & Parameters!YearMonth.Value & "    Store: " & Parameters!Store.Value & "    Printed " & Format(Now(), "yyyy-MM-dd HH:mm")
```

33. **Insert → Footer → Add Footer**. A text box at the right of the footer, **TextAlign** Right:

```vb
="Page " & Globals!PageNumber & " of " & Globals!TotalPages
```

34. A text box at the left of the footer with plain text: `Source: Meridian Enterprise Model (certified semantic model)`.
35. Click outside the body, then **Report Properties** (right-click the grey area around the page → **Report Properties → Page Setup**): Orientation **Landscape**, Paper **Letter**, margins **1 in** left/right, **0.75 in** top/bottom. Check that the body width (Properties of the Body → Size → Width) is at most 9 in; the matrix is about 7.1 in wide.
36. **Run**, then **Save**.

> 📷 _Screenshot: preview showing the header "Meridian Outfitters - Store P&L: Meridian Seattle", the coloured matrix and the footer "Page 1 of 1"._

> ✅ **Checkpoint B3:** Preview is exactly one page for any store; the header names the store from the StoreList dataset, the footer reads **Page 1 of 1**. Change Store to **Meridian Denver** (S013): the header updates and the total row reads **$21,093** revenue, **$22,240** target, **94.8%** (Khaki). Method as Checkpoint A, for S013.

## Part C: Export to PDF and Excel (≈10 min)

37. In preview (**Run**), open the **Export** dropdown on the toolbar and choose **PDF**. Save as `Meridian-Store-PnL-S001-2025-12.pdf` and open it.
38. Export again, this time **Excel**, and open the workbook.
39. Record the differences in a short note (three or four bullets). Expect: the PDF is a faithful page with header and footer; the Excel file has the header and footer text in cells above and below the grid (footer often in the sheet's page footer, visible only in Page Layout view or print preview), the numbers are numeric cells with the `$#,##0` and `0.0%` number formats applied, the background colours survive, column widths follow your text box widths, and `Now()` is a fixed value, not a formula.
40. Export **CSV** as well and open it in a text editor: only the data rows and the total, column headers from the text box names, no formatting or colours, and the Attainment values as decimals. This is the "data renderer" family from the lecture.

> ✅ **Checkpoint C:** The PDF is **1 page**. The Excel workbook has **1 sheet** whose Apparel revenue cell contains the number **4778.76** displayed as **$4,779**. The CSV has **8 data lines** (7 categories + Total) plus a header line.

## Part D: Publish and subscribe (≈15 min)

> If you have no workspace with paginated report permission, read this part and answer the two questions at its end.

41. **File → Publish**. Sign in if asked, pick **Meridian Analytics (Dev)** (the workspace holding Meridian Enterprise Model), and set the name to **Meridian Store P&L** (the Service name; the local file stays `Meridian-Store-PnL.rdl`), **Publish**.
42. In the Power BI service, open the workspace. The item appears with the paginated report icon. Click it: the report renders in the browser with the parameter bar at the top. Because the data source is a semantic model in the same tenant, no credentials need to be set, but check **… → Manage → Data source credentials** once; it should show your model with *Authenticated* status.
43. Set Store to **Meridian Seattle**, Month **2025-12**, **View report**. Compare with Checkpoint B1.
44. **Subscribe to report** (toolbar). Click **Add new subscription**: recipient **you**; Subject `Store P&L - Seattle - 2025-12`. In the **Report parameters** section choose **Set current parameter values** (wording may differ slightly) and set Store = **Meridian Seattle**, Month = **2025-12**. Attachment format **PDF**. Frequency: for the lab choose **Daily**, a time five minutes from now, so you can see it arrive; in production Marcus wants **Monthly** on the 1st. **Save and close**.
45. Add a **second subscription**: Subject `Store P&L - Denver - 2025-12`, Store = **Meridian Denver** (S013), Month 2025-12, format **Excel**, same schedule.
46. Wait for the two emails. Open both attachments: Seattle's PDF matches Checkpoint B1; Denver's Excel shows the Checkpoint B3 total.
47. Edit both subscriptions to **Monthly**, day 1, 07:00, or delete them if this is a shared tenant.

> ✅ **Checkpoint D:** Two subscriptions exist on the report, with different parameter values and formats, and the two emails contain different stores. The subscription list shows the parameter values you set.

*Questions if you could not publish:* (1) In a Pro workspace, who can open this report? (2) Marcus wants all 39 store managers served; what are the two documented ways to do it without 39 hand-made subscriptions? (Answers in the key.)

## Part E: Embed in the executive report (≈10 min)

48. In Power BI Desktop, open `Meridian-Executive.pbix`, the thin report on **Meridian Enterprise Model** from Module 05 Part H. Add a page named **Store P&L**.
49. **Visualizations → Paginated report** (a built-in visual, the icon with a page and a folded corner; scroll the pane if you do not see it). Click **Connect to report**, pick **Meridian Analytics (Dev)** and **Meridian Store P&L**, **Set parameters**.
50. In the parameter mapping dialog, map **Store** to the field `Stores[StoreID]` (drag the field into the visual's **Parameters** well first; it appears in the dropdown) and **YearMonth** to `Dates[YearMonth]`. Click **See report**.
51. Add a **Slicer** on `Stores[StoreName]` (single select) and a **Slicer** on `Dates[YearMonth]` (single select, or a dropdown). Select **Meridian Seattle** and **2025-12**: the visual renders the P&L.
52. Format pane → **Paginated report** section: turn **Toolbar** on so viewers can export, and **Auto-apply filters** on so the visual re-renders when the slicer changes. Select **Meridian Denver**: the visual shows Denver's page.
53. **File → Save**, then **Home → Publish** the executive report to the same workspace, replacing **Meridian Executive**. Open it in the browser, change the slicer, and use the visual's toolbar to export the P&L to PDF.

> ✅ **Checkpoint E:** With Seattle and 2025-12 selected, the embedded visual shows the same total row as Checkpoint B1 (**$19,223 / 98.0%**). With two stores selected the visual asks for a single value, because the Store parameter does not allow multiple values.

## Part F: Row-level security behaviour (≈10 min)

The model carries the Level 2 roles **Region Manager** (dynamic, from `security_region_access.csv`), **Store Manager** and **Executive**.

54. If you have a test account that is a member of **Region Manager** and a workspace **Viewer** (for example the account mapped to Kari Anderson, Mountain), sign in as that account in a private browser window and open **Meridian Store P&L**. The **Store** parameter list contains only the six Mountain stores (S013 Denver among them); choosing it renders normally. Typing another store's ID into the URL (`&rp:Store=S001`) renders an **empty matrix**, because the DAX query returns no rows for a store the role cannot see.
55. Open the executive report as the same account: the paginated report visual follows the slicer, which itself only lists Mountain stores.
56. If you have no test account, write down the expected behaviour (steps 54–55) and the subscription nuance: the subscription you created in Part D runs as **you**. If you subscribed Kari to Seattle's P&L, she would receive Seattle's figures, because the render uses the owner's identity, not the recipient's.

> ✅ **Checkpoint F:** As a Mountain Region Manager, `StoreList` returns **6** stores and the P&L for S001 is empty; as yourself (workspace Admin/Member) it returns **40** and renders every store. Physical stores per region come from REFERENCE_NUMBERS (Mountain 6).

## Wrap-up

- Save `Meridian-Store-PnL.rdl`; keep **Meridian Store P&L** published in **Meridian Analytics (Dev)**, with monthly subscriptions for S001 and S013, and the **Store P&L** page in **Meridian Executive**. The model project `Meridian-L3-M05.pbip` is unchanged; Module 9 reopens it.
- What you built: a parameterised paginated report over the certified model using only model measures; formatted, colour-coded, with header, footer and totals computed as ratios of sums; delivered by subscription, embedded in an interactive report, and respecting RLS.
- What's next: Module 07 scripts the same workspace: it refreshes **Meridian Enterprise Model**, exports **Meridian Executive** to PDF from Python and PowerShell (the export-to-file REST API renders paginated reports with parameter values too, which is how 39 store PDFs would be produced), and a Power Automate flow emails the export after refresh.

## Stretch goals

1. **12-month revenue sparkline per category.** Add dataset `Trend12` (in `snippets/datasets.dax`): it returns Category × YearMonth × Revenue for the twelve months ending at `@YearMonth`. Insert a second **Matrix** on `Trend12` with `Category` on Rows; delete the automatic column group; in the data cell right-click → **Insert → Sparkline** (Line). In the sparkline's chart data, set **Values** = `Sum(Fields!Revenue.Value)` and **Category Groups** = `YearMonth`. Align it beside the P&L matrix (or place it in a new column of the P&L matrix using a nested matrix inside a rectangle). — *Answer:* for Seattle, December 2025, Water Sports peaks at **$18,656.24** in July 2025 and has **no sales** in January and November 2025, so its sparkline has two gaps (set the chart's **EmptyPoint** behaviour or use `=IIF(IsNothing(...), 0, ...)` if you want zeros); Camping peaks in June at **$4,660.36**. Method: pandas SUM of LineTotal by Category × month for S001 in 2025.
2. **One page per store with a List and a multi-value parameter.** Add a parameter **Stores** (Text, **Allow multiple values**, available values from StoreList, default S001 and S013) and dataset `PnLMulti` from the snippets, which filters with `PATHCONTAINS ( @Stores, Stores[StoreID] )`. In `PnLMulti`'s **Dataset Properties → Parameters**, set the value of `Stores` to `=Join(Parameters!Stores.Value, "|")` so the DAX query receives one pipe-delimited string. Insert a **List** on `PnLMulti`, group it on `StoreID` (**Row Groups → Details → Group Properties → Group on `Fields!StoreID.Value`**), tick **Page Breaks → Between each instance of a group** and **Reset page number**, and place a text box `=Fields!StoreName.Value` and a copy of the matrix (bound to `PnLMulti`) inside the list. — *Answer:* with the default two stores the preview is **2 pages**, Seattle total **$19,223 / 98.0%** then Denver **$21,093 / 94.8%**; with all 40 stores selected it is 40 pages. The drag-and-drop Query Designer generates a different construct (`RSCustomDaxFilter`) for multi-value parameters; the Join + PATHCONTAINS pattern is the hand-written equivalent documented by Microsoft and the community, and it needs the parameter to be joined with a character that never appears in a StoreID.
3. **Indicator instead of colours.** Insert a sixth column with an **Indicator** (3 traffic lights) on Attainment with ranges 0–0.85 red, 0.85–0.95 yellow, 0.95+ green. — *Answer:* same bands as the IIF; set the indicator's **States Measurement Unit** to *Numeric* so the ranges are not percentages of the column's min/max.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Every Target cell shows $19,609 and attainment is wrong | Query groups by `Products[Category]`; only the `Category` bridge filters Targets | Use `Category[Category]` in SUMMARIZECOLUMNS (step 11) |
| Total attainment shows 670.6% | Add Total wrote `Sum(Fields!Attainment.Value)` | Replace with `Sum(Revenue) / Sum(Target)` (step 23) |
| "The expression references the field 'StoreName' which does not exist in the dataset" in the header | `Fields!` used in a page header without a dataset scope | Use `Lookup(..., "StoreList")`, `Parameters!Store.Label` or `ReportItems!` (step 31) |
| Every page is followed by a blank page in the PDF | Body wider than page width minus margins | Report Properties → Page Setup: landscape, 1 in margins; body ≤ 9 in (step 35) |
| Query Designer says the parameter has no value / prompts every time | Parameter has no default, or Parameters tab mapping missing | Set defaults (steps 14–15); check Dataset Properties → Parameters shows `[@Store]` |
| Publish fails or the item cannot be opened by colleagues | Workspace or licence does not allow paginated reports for that user | Pro workspace: viewers need Pro; F64+/P capacity: free viewers allowed; check the Microsoft Learn requirements page |
| Paginated report visual shows a parameter prompt instead of the report | More than one value in the mapped field, or no mapping | Single-select slicer; map both parameters (steps 50–51) |
| Subscription email says the attachment could not be created | Export too large or timed out | Reduce rows (filter in DAX), avoid detail dumps; check the documented attachment limit |

## Answer key

All queries and expressions used in this lab, in order (also in `snippets/`):

```dax
-- StoreList
EVALUATE
SUMMARIZECOLUMNS ( Stores[StoreID], Stores[StoreName], Stores[Region] )
ORDER BY Stores[StoreID]

-- MonthList
EVALUATE
SUMMARIZECOLUMNS (
    Dates[YearMonth],
    FILTER ( VALUES ( Dates[Date] ), Dates[Date] <= DATE ( 2026, 10, 31 ) )
)
ORDER BY Dates[YearMonth] DESC

-- PnL  (parameters: Store → [@Store], YearMonth → [@YearMonth])
EVALUATE
SUMMARIZECOLUMNS (
    Category[Category],
    FILTER ( VALUES ( Stores[StoreID] ), Stores[StoreID] = @Store ),
    FILTER ( VALUES ( Dates[YearMonth] ), Dates[YearMonth] = @YearMonth ),
    "Revenue",    [Total Revenue],
    "Cost",       [Total Cost],
    "Margin",     [Gross Margin],
    "Target",     [Target Revenue],
    "Attainment", [Attainment %]
)
ORDER BY Category[Category]
```

```vb
' Total attainment (ratio of sums)
=IIF(Sum(Fields!Target.Value) = 0, 0, Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value))

' Formats (Format property)
$#,##0
0.0%

' Attainment background colour (data cell)
=IIF(Fields!Attainment.Value >= 0.95, "LightGreen", IIF(Fields!Attainment.Value >= 0.85, "Khaki", "LightCoral"))

' Attainment background colour (total cell)
=IIF(Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value) >= 0.95, "LightGreen", IIF(Sum(Fields!Revenue.Value) / Sum(Fields!Target.Value) >= 0.85, "Khaki", "LightCoral"))

' Header
="Meridian Outfitters - Store P&L: " & Lookup(Parameters!Store.Value, Fields!StoreID.Value, Fields!StoreName.Value, "StoreList")
="Month: " & Parameters!YearMonth.Value & "    Store: " & Parameters!Store.Value & "    Printed " & Format(Now(), "yyyy-MM-dd HH:mm")

' Footer
="Page " & Globals!PageNumber & " of " & Globals!TotalPages

' Stretch 2: multi-value parameter passed to DAX
=Join(Parameters!Stores.Value, "|")
```

Part D questions: (1) In a Pro workspace every viewer needs a Pro licence (free users can view only on Premium P or Fabric F64+ capacity). (2) A multi-value Store parameter with a list grouped on StoreID and a page break per group gives one PDF with 39 pages for one subscription; or automate per-store exports with the export-to-file REST API / Power Automate (Module 07). Power BI has no data-driven subscriptions in the Reporting Services sense.

Checkpoint values:

| Checkpoint | Expected | Source / method |
|---|---|---|
| A | PnL preview 7 rows; Apparel 4778.76 / 4429 / 1.0790; StoreList 40 rows; MonthList 58 | pandas: SUM(LineTotal), SUM(LineCost) by Category for S001, Dec 2025; targets_monthly S001/2025/12; 40 stores; 58 months 2022-01 → 2026-10 |
| B1 | Seattle total $19,223 / $10,041 / $9,182 / $19,609 / 98.0% (19,222.81 / 10,041.02 / 9,181.79 / 0.9803); category rows as tabled | same |
| B2 | Colorado Springs (S015): Climbing 85.0% coral, Apparel 89.0% khaki, rest green; total $24,834 / $25,341 / 98.0% | same method for S015 |
| B3 | 1 page; Denver (S013) total $21,093 / $22,240 / 94.8% | same method for S013 |
| C | PDF 1 page; Excel 1 sheet, Apparel cell 4778.76; CSV 8 data lines | export observation |
| D | 2 subscriptions, different stores and formats | service observation |
| E | embedded visual total $19,223 / 98.0% for Seattle; prompt with 2 stores selected | as B1 |
| F | Region Manager (Mountain): 6 stores in list, S001 renders empty; Admin: 40 | REFERENCE_NUMBERS physical stores per region |
| Stretch 1 | Water Sports S001 2025 peak $18,656.24 (Jul), no sales Jan and Nov; Camping peak $4,660.36 (Jun) | pandas SUM(LineTotal) by Category × month |
| Stretch 2 | 2 pages for S001 + S013; 40 pages for all stores | as B1/B3 |
