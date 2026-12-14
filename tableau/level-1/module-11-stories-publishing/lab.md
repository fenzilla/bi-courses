# Lab 11: The Meridian Growth Story: build, publish, share

**Course:** Tableau · Level 1 · Module 11
**Time:** 75 minutes (Part A 25 · Part B 25 · Part C 15 · Part D 10)
**Stakeholder request:** Dana Whitfield, CEO, asks: "I'm presenting five years of Meridian to the board. Give me a story I can click through in five steps, put it somewhere the board can open it, and send Lena a PDF and a slide for the pack."
**You will build:** a five-point Tableau story, a published workbook (Tableau Public or Tableau Cloud), a separately published **Meridian Sales** data source, and PDF / PowerPoint / Excel exports.
**Start from:** `Meridian-L1-M10.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M11.twbx` plus the link to your published viz

## Before you start

- Files needed: `Meridian-L1-M10.twbx`. If rejoining: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`.
- Accounts: Part B offers two paths. **Public path:** a free Tableau Public account (public.tableau.com). **Cloud path:** a Tableau Cloud trial or student site where your site role is **Creator**. If you have neither, follow the *Offline alternative* at the end of Part B.
- Concepts from the lecture this lab exercises: story points, captions, Update/Revert, navigator styles and story size (slides "What a story is", "Building a story, point by point", "Story or dashboard?", "Navigator styles (Layout tab)", "Demo: the first two points of the Meridian Growth Story"); Save to Tableau Public, hide from profile, download toggle, embed code ("What Tableau Public is", "Tableau Public: limits and strengths", "Publishing to Tableau Public"); projects, Publish Workbook options, web authoring, subscriptions, alerts, Bridge ("Tableau Cloud vs Tableau Server" through "Also in the sharing toolbox"); publishing a data source and Replace Data Source ("Publish the data source separately: why Sam insists"); exports ("Export options: handing over a static copy", "Demo: three exports in three minutes").
- Sheet and field names below are those used in Labs 02–10: fields `Order Date`, `Line Total`, `Channel`, `Category`; sheets *Revenue Trend*, *Revenue by Category*, *Category × Year*, *Store Map*, the four KPI sheets (*KPI Revenue*, *KPI Margin %*, *KPI Orders*, *KPI AOV*) and the dashboards *Sales Overview* and *Products*. The sheet *Revenue by Year* that you build in Part A is new: Module 1 used that name on the old data source, but Lab 2 deleted those sheets.

### Rejoining if you don't have the previous file

1. Open Tableau Desktop (or Tableau Public). **Connect → Text file** → `sales_all.csv`.
2. On the Data Source page, **Add** `products.csv` and `stores.csv` from the left pane and drag each onto the canvas to relate them on `ProductID` and `StoreID` (relationship, not join).
3. Rename the data source to **Meridian Sales** (double-click its name at the top left of the Data Source page) and rename the fields as in the Module 2 rename table, at minimum `OrderDate` → **Order Date**, `LineTotal` → **Line Total**, `LineCost` → **Line Cost**, `StoreName` → **Store Name**, `StoreID` → **Store ID**.
4. Switch the connection to **Extract** (top right) and save the extract when prompted.
5. Build three quick sheets: **Revenue Trend** (`Order Date` as continuous MONTH on Columns, `SUM(Line Total)` on Rows, line), **Revenue by Category** (`Category` on Rows, `SUM(Line Total)` on Columns, sorted descending bar), and a **KPI Revenue** text sheet (`SUM(Line Total)` on Text). Build a dashboard **Sales Overview** (fixed 1200 × 800) holding the three.
6. Save as `Meridian-L1-M10.twbx` and continue. Your story will have simpler visuals than a classmate's but every checkpoint number will match.

---

## Part A: Build the "Meridian Growth Story" (≈25 min)

The story needs five points. Points 1 and 4 reuse existing content; points 2, 3 and 5 need three small new worksheets. Build the worksheets first.

### A1. Three supporting worksheets

1. **Worksheet → New Worksheet**. Rename it **Revenue by Year** (double-click the tab).
2. Drag `Order Date` to **Columns**. Right-click the pill → choose the discrete **Year** (the blue one near the top of the menu).
3. Drag `Line Total` to **Rows** (it becomes `SUM(Line Total)`). Marks card type: **Bar**.
4. Drag `Line Total` to **Label** on the Marks card so each bar shows its value.
5. Drag `Line Total` to **Label** a second time. Right-click this second pill → **Quick Table Calculation → Percent Difference**. It computes year over year (Table across is correct here).
6. Right-click the YoY pill → **Format…** → Numbers: Percentage, 1 decimal place.
7. **Worksheet → New Worksheet**. Rename it **Seasonality by Category**.
8. Drag `Order Date` to **Columns**, right-click → discrete **Month** (shows Jan … Dec).
9. Drag `Line Total` to **Rows**. Drag `Category` to **Color**. Marks type: **Line**.
10. Drag `Category` to **Filters** → tick only **Water Sports** and **Apparel** → **OK**. (This is the version Dana wants; the full seven-line version is a stretch goal.)
11. **Worksheet → New Worksheet**. Rename it **Online Share by Year**.
12. Drag `Order Date` to **Columns** as discrete **Year**. Drag `Line Total` to **Rows**. Drag `Channel` (from Stores) to **Color**. Marks type: **Bar**.
13. Right-click the `SUM(Line Total)` pill on Rows → **Quick Table Calculation → Percent of Total**.
14. Right-click the same pill → **Compute Using → Channel**. Each year now stacks to 100%.
15. Drag `Line Total` to **Label**, right-click → **Quick Table Calculation → Percent of Total**, right-click → **Compute Using → Channel**, then **Format…** → Percentage, 2 decimals.

> 📷 _Screenshot: Online Share by Year showing five 100% stacked bars with the Online segment labelled 36.04% in 2022 and 49.00% in 2026._

> ✅ **Checkpoint A1:** On *Revenue by Year*, the 2025 bar is labelled **$11,815,659.61** and its YoY label reads **12.9%**. On *Online Share by Year*, the Online segment reads **36.04%** (2022), **39.77%** (2023), **43.37%** (2024), **45.65%** (2025), **49.00%** (2026). Method: SUM(Line Total) by Year; Online % = Online revenue ÷ total revenue for that year, from REFERENCE_NUMBERS "Revenue by channel and year".

### A2. The story

16. **Story → New Story**. Double-click the new tab and rename it **Meridian Growth Story**.
17. In the **Story** pane (left), find **Size** at the bottom. Choose **Custom size** and type **1200 × 900** (our dashboards are 1200 × 800; the extra height makes room for the navigator).
18. **Point 1.** Drag the **Sales Overview** dashboard from the Story pane onto the canvas. Click **Add a caption** and type: `Meridian sold $50.6M across 2022–2026`.
19. **Point 2.** Click **Blank** in the Story pane (a new empty point appears in the navigator). Drag **Revenue by Year** onto it. Caption: `Revenue grew about 12% a year: $8.2M in 2022 to $11.8M in 2025`.
20. On this point, click the 2026 bar, right-click → **Exclude** (2026 is January–October only, so it would look like a drop). Two small buttons appear above the point: click **Update** to save the excluded state to the point.
21. Now click **Revert** once to see what it does: nothing changes, because Update already saved the state. (If you had clicked Revert before Update, 2026 would have returned.)
22. **Point 3.** **Blank** → drag **Seasonality by Category**. Caption: `Seasonality: Water Sports peaks in summer, Apparel in Nov–Dec`.
23. **Point 4.** **Blank** → drag **Revenue by Category**. It still carries the Module 6 `Selected Measure` and Margin % filter; set **Select Measure** to Revenue and, if the sheet does not already show a % of total label, drag `Line Total` to **Label**, right-click → **Quick Table Calculation → Percent of Total**. Caption: `Water Sports is 39.2% of all revenue: one category, two-fifths of the business`.
24. **Point 5.** **Blank** → drag **Online Share by Year**. Caption: `Online has grown from 36% of revenue in 2022 to 49% in 2026`.
25. Click the **Layout** tab in the Story pane. Under **Navigator style** confirm **Caption boxes** is selected (try **Numbers** and **Dots** to see the difference, then return to Caption boxes). Leave **Show arrows** ticked.
26. Click the first caption in the navigator, then press **F7** (Presentation mode) and click through all five points. Press **Esc** to exit.
27. Rename the workbook's story tab if needed and **File → Save** as `Meridian-L1-M11.twbx` (keep saving as you go).

> 📷 _Screenshot: the story in Presentation mode on point 4, Caption boxes navigator across the top, Water Sports bar labelled 39.20%._

> ✅ **Checkpoint A2:** The navigator shows exactly **5** caption boxes. Point 4's Water Sports bar is labelled **39.20%** (REFERENCE_NUMBERS "Revenue by category": $19,838,886.94 ÷ $50,613,219.96). Point 2 shows four bars (2022–2025) because the exclusion was saved with **Update**.

---

## Part B: Publish (≈25 min). Choose ONE path.

### Path 1: Tableau Public

28. Check every data source is an extract: in the **Data** menu, each data source should show **Extract** ticked. If not, **Data → Meridian Sales → Extract Data… → Extract**.
29. **File → Save to Tableau Public As…** (in the Tableau Public app: **File → Save to Tableau Public**). Sign in with your Public account.
30. Name the workbook **Meridian L1 M11 – Growth Story** and click **Save**. Wait for the upload; your browser opens the viz page.
31. On the viz page click the **settings (gear) / Edit Details** control. Turn **off** **Show Viz on Profile**. Click **Save**.
32. In the same settings, turn **off** **Allow workbook and data download** (Meridian data is synthetic, but practise protecting it). Save.
33. Click **Share**. Copy the **Link** into a text file named `Meridian-L1-M11-link.txt`. Then copy the **Embed Code** (an `<iframe>`/`<div>` HTML snippet) into the same file.
34. Test: open a **private/incognito** browser window and paste the link. The story should open, with the Caption boxes navigator, without you being signed in.
35. Go to your profile page (click your name). Confirm the Growth Story does **not** appear in your gallery.

> ✅ **Checkpoint B (Public):** The link opens in a private window and shows 5 story points; the viz is absent from your public profile; the viz page shows no Download button for the workbook.

### Path 2: Tableau Cloud (trial or student site)

36. In your browser, sign in to your Tableau Cloud site. Click **Explore** in the left navigation.
37. **New → Project**. Name: **Meridian Analytics (Dev)**. Description: `Development project for Level 1 Tableau labs`. **Create**.
38. Back in Desktop: **Server → Sign In…**. Enter your Cloud URL (for example `https://10ax.online.tableau.com` or the pod shown in your browser), sign in, pick your site if asked.
39. **Server → Publish Workbook…**.
40. **Project:** Meridian Analytics (Dev). **Name:** `Meridian L1 M11 – Growth Story`. **Description:** `Dana's five-point board story`. **Tags:** `meridian, sales, level-1`.
41. **Sheets → Edit**: untick the three new helper worksheets (*Revenue by Year*, *Seasonality by Category*, *Online Share by Year*) and any other helper sheets; keep **Sales Overview** and **Meridian Growth Story** ticked. (The story still works; hidden sheets are published but not shown as tabs.)
42. **Permissions:** leave at project defaults. **Data Sources:** leave as *Embedded in workbook* for now (Part C changes this).
43. **More Options:** tick **Show sheets as tabs** and **Include external files**. Click **Publish**. When the upload completes your browser opens the published workbook.
44. Open the **Sales Overview** view in the browser. Click **Edit** (top toolbar) to enter **web authoring**. In the sheet list at the bottom, open **Revenue by Category**, drag `Region` to the **Filters** shelf → **OK**, right-click the pill → **Show Filter**. Click **Publish** (or **Save**) in the web authoring toolbar, then **Done**.
45. Back on the view, click **Watch → Subscriptions**. Choose **Weekly**, a day and time, format **Image**, tick **Don't send if view is empty**, subject `Weekly Sales Overview`. **Subscribe**.
46. Open the **Meridian Growth Story** view and step to point 2 (the yearly bars). A data-driven alert needs a continuous numeric axis, so a text-only KPI has none. In Desktop, create one more sheet **KPI Revenue (alert)**: drag `Line Total` to **Rows** (a single bar with a continuous axis). Republish the workbook (**Server → Publish Workbook**, same name, overwrite) with this sheet ticked.
47. In the browser open **KPI Revenue (alert)**. Click the **revenue axis** to select it, then **Watch → Alerts → Create**. Condition: **Above or equal to**, threshold **50,000,000**, frequency **Once daily at most**, subject `Revenue passed $50M`. **Create Alert**. Because total revenue is $50,613,219.96 the alert is already true and will fire on its next check.
48. Click the **Meridian Sales** data source (workbook page → **Data Sources** tab, or after Part C the published source) and look for **Extract Refreshes**. Note the message: an extract built from a local file cannot be scheduled from Cloud without **Tableau Bridge**. Write one sentence in `Meridian-L1-M11-link.txt` explaining why (Cloud cannot reach a file on your laptop; Bridge, installed inside the network, would run the refresh). Copy the workbook URL into the same file.

> 📷 _Screenshot: the Cloud workbook page showing the Sales Overview and Meridian Growth Story tabs, with the Watch menu open._

> ✅ **Checkpoint B (Cloud):** The workbook sits in **Meridian Analytics (Dev)** with two visible tabs; a subscription appears under your name → **My Content → Subscriptions**; one alert appears under **My Content → Alerts** with threshold **$50,000,000**; the Region filter you added in web authoring is visible on Revenue by Category.

### Offline alternative (no Public or Cloud account)

Complete Part A and Part D in full. For Part B, write a half-page `publish-plan.md` that lists, for the Cloud path: the project name, the workbook name and tags, which sheets you would publish and why, which More Options you would tick, the subscription schedule, the alert condition and the view it would attach to, and why the extract refresh needs Tableau Bridge. Then do Part C using **File → Export As Packaged Data Source** (see C-offline).

---

## Part C: Publish the data source separately (≈15 min)

Sam wants one trusted **Meridian Sales** source other analysts can reuse.

49. In Desktop (signed in to Cloud for Path 2): **Server → Publish Data Source → Meridian Sales**.
50. **Project:** Meridian Analytics (Dev). **Name:** `Meridian Sales`. **Description:** `Order-line sales 2022–2026 (58 monthly files unioned) related to Products, Stores, Customers and Dates. Extract.` **Tags:** `meridian, sales`.
51. Leave **Update workbook to use the published data source** ticked if offered. Click **Publish**. Your browser opens the published data source page; note the **Extract Refreshes** tab (Bridge needed for schedules).
52. If the workbook did not switch automatically: in Desktop, **Data → New Data Source → Tableau Server**, choose **Meridian Sales** in Meridian Analytics (Dev), **Connect**. Then **Data → Replace Data Source…**: Current = the embedded *Meridian Sales*, Replacement = *Meridian Sales (Tableau Cloud)* → **OK**.
53. In the Data pane, the data source now shows the published (server) icon. Right-click the old embedded source → **Close** once nothing uses it.
54. Open the **Meridian Growth Story** and check every point still renders. **File → Save**.
55. **Public path:** Tableau Public cannot host a separate published data source. Instead **Data → Meridian Sales → Add to Saved Data Sources…** and save `Meridian Sales.tdsx` (choose the packaged type) next to your workbook. This is the file-based equivalent: a reusable, shareable data source. Open it in a new workbook (**Connect → Saved Data Sources**) to confirm it works.
56. **C-offline:** same as step 55.

> ✅ **Checkpoint C:** Point 1 of the story still shows total revenue **$50,613,219.96** after the replacement; the Data pane shows one data source. Cloud: the data source appears under **Meridian Analytics (Dev) → Data Sources**. Public/offline: `Meridian Sales.tdsx` exists and opens in a new workbook.

---

## Part D: Exports for the board pack (≈10 min)

57. Open the **Sales Overview** dashboard tab. **File → Print to PDF…**. Range: **Active sheet**. Paper: **Letter** (or A4), **Landscape**, Scaling **Automatic**. **OK** → save as `Meridian-Sales-Overview.pdf`.
58. **File → Export As PowerPoint…**. Tick **Sales Overview** and **Meridian Growth Story**. Save as `Meridian-Board.pptx`. Open it: a title slide plus one image slide per selected item.
59. Open the **Category × Year** highlight table worksheet (or build one: `YEAR(Order Date)` on Columns, `Category` on Rows, `SUM(Line Total)` on Text). **Worksheet → Export → Crosstab to Excel**. Excel opens; save as `Meridian-Category-by-Year.xlsx`.
60. Optional: **Dashboard → Export Image…** on Sales Overview → `Meridian-Sales-Overview.png`.
61. **File → Save** as `Meridian-L1-M11.twbx`.

> ✅ **Checkpoint D:** In the Excel export, Water Sports 2025 = **$4,634,831.55** and Camping 2025 = **$1,718,974.56** (REFERENCE_NUMBERS "Revenue by year × category"). The PDF is one landscape page; the PowerPoint has 3 slides (title + 2).

## Wrap-up

- Save as `Meridian-L1-M11.twbx`. Keep `Meridian-L1-M11-link.txt` (or `publish-plan.md`) and the three export files.
- What you built: a five-point story with insight captions and a Caption boxes navigator; a published workbook (hidden on Public, or in a Cloud Dev project with a subscription and an alert); a separately published / packaged Meridian Sales data source; PDF, PowerPoint and Excel exports.
- What's next: Module 12, the capstone, opens this file and asks for three dashboards plus a story, published.

## Stretch goals

1. Make the Seasonality point show all seven categories and add a sixth story point that **duplicates** point 3 (Story pane → **Duplicate**) with the filter set to **Camping** only, caption `Camping follows the same summer pattern`. — *Answer:* Duplicate copies the current point; change the Category filter to Camping on the copy and click **Update**. Camping's peak months are June–July, matching Water Sports.
2. (Cloud) Change the alert so it fires when any **yearly** revenue bar exceeds **$11M** using the *Revenue by Year* axis. Which years trigger it? — *Answer:* Only **2025** ($11,815,659.61); 2026 is $10,757,140.20 (Jan–Oct) and 2024 is $10,465,846.94.
3. Save the workbook also as a `.twb` (**File → Save As → Tableau Workbook**) and compare file sizes with the `.twbx`. Open the `.twb` on a machine without the data folder: what happens? — *Answer:* The `.twb` is a few hundred KB of XML with no data; Tableau cannot find the extract/CSV and asks you to locate it. The `.twbx` is many MB because the `.hyper` extract is zipped inside.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Story shows a dashboard squashed with scrollbars | Story size smaller than the dashboard | Story pane → Size → Custom 1200 × 900 (at least the dashboard's size plus ~100 px height) |
| My filter change on a point disappeared | Clicked Revert, or moved to another point without Update | Re-apply the change and click **Update** above the point |
| "Save to Tableau Public" is greyed out or errors about live data | A data source is still a live connection | Data → [source] → Extract Data…, then try again |
| Publish Workbook: "the data source contains a file that is not accessible" | Local file connection without packaging | Tick **Include external files** in More Options, or use an extract |
| Watch → Alerts is greyed out / "select a continuous axis" | The view has no continuous numeric axis (text KPI) | Alert on a bar or line sheet; select the axis first |
| Replace Data Source leaves fields with red exclamation marks | Field names differ between embedded and published source | Right-click the broken field → **Replace References…** and pick the matching field |
| Cloud refresh schedule cannot be created | Extract is from a local file; Cloud cannot reach it | Needs Tableau Bridge on a machine inside the network; note it and move on |

## Answer key

No calculated fields are written in this lab; the three computations are quick table calculations:

```text
Revenue by Year, YoY label:
  SUM([Line Total])  →  Quick Table Calculation: Percent Difference (Table across)
Revenue by Category, share label:
  SUM([Line Total])  →  Quick Table Calculation: Percent of Total
Online Share by Year, bar and label:
  SUM([Line Total])  →  Quick Table Calculation: Percent of Total  →  Compute Using: Channel
```

Equivalent explicit formulas, if you prefer to type them:

```text
// YoY % (table calc, Table across)
(ZN(SUM([Line Total])) - LOOKUP(ZN(SUM([Line Total])), -1)) / ABS(LOOKUP(ZN(SUM([Line Total])), -1))

// Share of total (table calc)
SUM([Line Total]) / TOTAL(SUM([Line Total]))
```

Story captions, in order:

1. Meridian sold $50.6M across 2022–2026
2. Revenue grew about 12% a year: $8.2M in 2022 to $11.8M in 2025
3. Seasonality: Water Sports peaks in summer, Apparel in Nov–Dec
4. Water Sports is 39.2% of all revenue: one category, two-fifths of the business
5. Online has grown from 36% of revenue in 2022 to 49% in 2026

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A1 | 2022 $8,207,620.96 · 2023 $9,366,952.25 (+14.13%) · 2024 $10,465,846.94 (+11.73%) · 2025 $11,815,659.61 (+12.90%); Online % 36.04 / 39.77 / 43.37 / 45.65 / 49.00 |
| A2 | 5 caption boxes; Water Sports 39.20%; point 2 shows 2022–2025 only |
| B (Public) | Link opens in private window; viz hidden from profile; download disabled |
| B (Cloud) | Workbook in Meridian Analytics (Dev), 2 tabs; 1 subscription (weekly); 1 alert (≥ $50,000,000); Region filter visible |
| C | Total revenue still $50,613,219.96 from the published / packaged source |
| D | Excel: Water Sports 2025 $4,634,831.55; Camping 2025 $1,718,974.56; PDF 1 page; PPTX 3 slides |
