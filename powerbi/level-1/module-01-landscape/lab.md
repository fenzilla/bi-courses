# Lab 01: Dana's first look at revenue

**Course:** Power BI · Level 1 · Module 01
**Time:** 60–75 minutes (plus up to 15 minutes if you still need to install Power BI Desktop)
**Stakeholder request:** Dana Whitfield, CEO, asks: "Before we build anything fancy, I just want one number I can trust: how much revenue has Meridian made since 2022, and how is it trending by year?"
**You will build:** A one-page Power BI report with a card showing total revenue and a column chart of revenue by year, saved as the first file in the course chain.
**Start from:** Nothing. This is the first lab; there is no previous file.
**Save as:** `Meridian-L1-M01.pbix`

## Before you start

- Files needed: `shared-data/data/L1-core/sales_all.csv` (169,502 rows, one per order line). Copy the whole `L1-core` folder to a short local path such as `C:\Meridian\data\L1-core`. Create a second folder, `C:\Meridian\work`, for your `.pbix` files. Avoid folders that OneDrive syncs and paths with spaces.
- A Windows 10 (64-bit) or Windows 11 PC, or a way to run Windows (see Part A).
- Concepts from the lecture this lab exercises: the analytics workflow (the "The analytics workflow" slide), Desktop vs Service (the "Power BI Desktop vs Power BI Service" slide), the Desktop UI tour (the "Power BI Desktop: the window at a glance" and "The four views and the ribbon" slides), Get data and default summarization (the "Getting data: from the Get data button to a loaded table" slide), and the demo (the "Demo: Dana's first look at revenue" slide).

### Rejoining if you don't have the previous file
Not applicable: Lab 01 starts from scratch. If you later lose `Meridian-L1-M01.pbix`, redo Parts C to E of this lab (about 25 minutes).

---

## Part A: Install Power BI Desktop (≈15 min, skip if already installed)

Power BI Desktop runs on Windows only. There is no Mac or Linux version, and the browser-based Power BI Service cannot replace it for these labs because it cannot open local files or build the data model the way Desktop does.

**On Windows (recommended path):**

1. Open the **Microsoft Store** app from the Start menu.
2. Search for **Power BI Desktop** (publisher: Microsoft Corporation) and click **Get** (or **Install**). The Store version updates itself automatically every month, which keeps you in step with the course.
3. If the Microsoft Store is blocked on your machine (common on company laptops), download the installer instead from the Microsoft Download Center page for Power BI Desktop (search "Download Power BI Desktop" on microsoft.com), choose the 64-bit `.exe`, and run it with the default options. You will need to re-download new versions yourself.
4. Launch **Power BI Desktop**. A welcome window appears; close it. If a sign-in prompt appears, you can skip it: signing in is only needed to publish (Module 11). If you do sign in, use a work or school account; personal accounts such as outlook.com are not accepted by the Power BI Service.
5. Check your version: **Help → About**. The course assumes a 2026 monthly release. Any release from the last few months is fine.

**On a Mac:** you need Windows. Pick one of these before the lab, because each takes time to set up:

- **Parallels Desktop** (paid): runs Windows 11 for ARM in a virtual machine on both Intel and Apple-silicon Macs. The smoothest option.
- **Another virtual machine**: VMware Fusion (free for personal use) or UTM (free) can run Windows 11 for ARM on Apple silicon, or Windows 10/11 on Intel Macs. Give the VM at least 8 GB of RAM.
- **A cloud Windows desktop**: Windows 365 Cloud PC, Azure Virtual Desktop, or a Windows virtual machine from any cloud provider, accessed through Remote Desktop. Your organization's IT team may already offer one; ask Sam's equivalent.
- **Boot Camp** only works on older Intel Macs.

Inside Windows, follow steps 1–5 above. Copy the `L1-core` folder into the Windows file system (not a shared Mac folder) to avoid slow or failing file connectors.

> ✅ **Checkpoint A:** Power BI Desktop opens to an empty report. **Help → About** shows a version number and the words "Power BI Desktop". If you have signed in, your name appears at the top right; if not, a **Sign in** link appears there instead. Both are fine.

## Part B: Tour the window (≈10 min)

Nothing to build yet; just find each part so the rest of the lab is familiar. Keep the empty report open.

1. Look at the **ribbon** across the top. Click each tab in turn and read the group names: **Home**, **Insert**, **Modeling**, **View**, **Optimize**, **Help**. Return to **Home**.
2. On the **Home** tab, find the **Get data** button at the left. Click the small arrow under it to see the short list of common sources (Excel workbook, Text/CSV, Web, SQL Server and others). Press **Esc** to close the list without choosing anything.
3. Next to **Get data**, find the **OneLake catalog** button. It browses Microsoft Fabric items in the cloud; you will not use it in Level 1. Do not click it now, or if you do, close the window it opens.
4. Look at the **left edge** of the window for the column of view icons. Hover over each to read its tooltip: **Report view** (top, selected), **Table view**, **Model view**, **DAX query view**. Depending on your release you may also see a **TMDL view** marked as preview; ignore it.
5. Click **Table view**, then **Model view**, then back to **Report view**. Both are empty because you have not loaded data yet.
6. On the right, identify the three panes side by side: **Filters**, **Visualizations**, and **Data**. Each has a small arrow at its top that collapses it to a thin strip; click the arrow on the **Filters** pane to collapse it, then click the strip to expand it again.
7. Look at the **bottom** of the canvas: a tab labelled **Page 1** and a **+** button for adding pages, like worksheet tabs in Excel.
8. Open **View** on the ribbon. Note the **Show panes** group (or similar), where you can turn panes back on if one disappears. Return to **Home**.

> 📷 _Screenshot: Power BI Desktop in Report view, empty canvas, with the Home tab active and the Filters, Visualizations and Data panes visible on the right._

> ✅ **Checkpoint B:** You can point to the four view icons on the left, the six ribbon tabs across the top, and the three panes on the right. The **Data** pane is empty and says there is no data yet.

## Part C: Load the sales data (≈10 min)

1. **Home → Get data → Text/CSV**. (Click the arrow under **Get data** and choose **Text/CSV**, or click the main button and pick **Text/CSV** from the gallery, then **Connect**.)
2. Browse to your local copy of `L1-core`, select `sales_all.csv`, and click **Open**.
3. A preview window appears. Check the three dropdowns at the top read **File origin: 65001: Unicode (UTF-8)**, **Delimiter: Comma**, and **Data type detection: Based on first 200 rows**. Check the columns: `OrderID`, `OrderLineID`, `OrderDate`, `ShipDate`, `CustomerID`, `ProductID`, `StoreID`, `Quantity`, `UnitPrice`, `Discount`, `LineTotal`, `LineCost`, `PromoCode`. `OrderDate` and `ShipDate` should show a calendar icon (date type); `LineTotal` should show a decimal number icon.
4. Click **Load** (not **Transform data**; that opens Power Query, which is Module 3). A progress window appears for a few seconds.
5. In the **Data** pane on the right, expand the table **sales_all**. You should see its 13 fields. Numeric fields (`Quantity`, `UnitPrice`, `Discount`, `LineTotal`, `LineCost`, `ProductID`) show a small sigma (Σ) icon, which means Power BI will summarize them by default.
6. Click **Table view** on the left edge. The rows appear in a grid. Look at the status bar at the bottom left: it reports the table name and row count.
7. Return to **Report view**.

> 📷 _Screenshot: Table view showing sales_all with the status bar reading 169,502 rows._

> ✅ **Checkpoint C:** In Table view the status bar reads **Table: sales_all (169,502 rows)**. In the Data pane, `sales_all` has **13** fields, and `OrderDate` shows a date (calendar) icon. If the count is different, see Troubleshooting.

## Part D: Build Dana's revenue card and the chart by year (≈20 min)

### D1: Format revenue as currency

Doing this once means every visual shows dollars.

1. In the **Data** pane, click the field name **LineTotal** (click the text, not the checkbox) so it is highlighted.
2. A **Column tools** tab appears on the ribbon. Click it.
3. In the **Formatting** group, open the **Format** dropdown and choose **Currency**. Leave the currency symbol as **$ English (United States)** and set the decimal places box to **2**.
4. In the **Properties** group of the same tab, confirm **Summarization** reads **Sum**. This is the default summarization: the reason you will get a total without writing a formula.

### D2: The total revenue card

5. Click an empty area of the report canvas so no visual is selected.
6. In the **Visualizations** pane, click the **Card** visual (the icon showing a large "123"). Recent releases also offer a newer card visual, listed separately with a different icon; use the classic **Card** so the setting names below match. An empty card appears on the canvas.
7. With the card selected, drag **LineTotal** from the **Data** pane into the **Fields** well of the card (or tick its checkbox). The well reads **Sum of LineTotal** and the card shows **$50.61M**.
8. Still with the card selected, click the **Format visual** icon in the Visualizations pane (the paintbrush). Expand **Callout value**.
9. Set **Display units** to **None** and **Value decimal places** to **2**. The card now reads **$50,613,219.96**.
10. Optionally expand **Category label** and leave it on, so the card is titled "Sum of LineTotal". (Module 7 replaces this implicit measure with a proper "Total Revenue" measure.)
11. Drag the card's corner handle to make it about a quarter of the canvas wide and move it to the top left.

> 📷 _Screenshot: a card visual at the top left of the canvas reading $50,613,219.96 with the label Sum of LineTotal._

> ✅ **Checkpoint D1:** The card reads **$50,613,219.96**. Method: SUM of `LineTotal` across all 169,502 rows, no filters. If you see **50.61M**, Display units is still Auto. If you see a count or a different number, see Troubleshooting.

### D3: Revenue by year

12. Click an empty area of the canvas so the card is no longer selected.
13. In the **Visualizations** pane, click **Clustered column chart**. An empty chart appears; move it to the right of the card and enlarge it.
14. Drag **OrderDate** from the Data pane into the **X-axis** well. Because Power BI's Auto date/time feature is on by default, it arrives as a **Date Hierarchy** with the levels Year, Quarter, Month, Day. The chart shows the top level, **Year**.
15. Drag **LineTotal** into the **Y-axis** well. It reads **Sum of LineTotal**. You should see five columns, 2022 to 2026, rising each year except 2026, which is lower because the data ends in October 2026.
16. Hover over each column. The tooltip shows the year and the exact value.
17. Optional: in **Format visual**, turn on **Data labels** so the values print above the columns (they will appear in millions, such as 8.21M, which is fine).
18. Optional: in **Format visual → Title**, change the title text to **Revenue by year**.

> 📷 _Screenshot: a clustered column chart with five columns labelled 2022, 2023, 2024, 2025, 2026, the 2025 column the tallest, and a tooltip over 2025 reading $11,815,659.61._

> ✅ **Checkpoint D2:** Hovering the five columns shows these values (SUM of `LineTotal` by year of `OrderDate`):
>
> | Year | Revenue |
> |---|---|
> | 2022 | $8,207,620.96 |
> | 2023 | $9,366,952.25 |
> | 2024 | $10,465,846.94 |
> | 2025 | $11,815,659.61 |
> | 2026 | $10,757,140.20 (January to October only) |
>
> If you see one column per day or per date instead of per year, see Troubleshooting.

## Part E: Rename the page and save (≈5 min)

1. At the bottom of the canvas, double-click the **Page 1** tab (or right-click it and choose **Rename Page**). Type **Revenue overview** and press **Enter**.
2. **File → Save as**. Browse to your work folder (for example `C:\Meridian\work`).
3. Enter the file name **Meridian-L1-M01** and keep the file type as **Power BI files (*.pbix)**. Click **Save**.
4. Check the window title bar now reads **Meridian-L1-M01 - Power BI Desktop**.
5. Close Power BI Desktop, then reopen the file by double-clicking it in File Explorer. The card and chart should reappear exactly as you left them, because a `.pbix` file stores the data as well as the report.

> ✅ **Checkpoint E:** `Meridian-L1-M01.pbix` exists in your work folder, is larger than 1 MB (it contains the 169,502 rows), and reopens to a page named **Revenue overview** with the card reading **$50,613,219.96**.

## Wrap-up

- Save as `Meridian-L1-M01.pbix` (done in Part E).
- What you built: a working Power BI Desktop installation; one loaded table of 169,502 order lines; a card and a column chart answering Dana's question using only default summarization and the automatic date hierarchy.
- What's next: Module 02 opens this file. Sam from IT hands over the full set of raw extracts (products, stores, customers, dates, an Excel workbook and a folder of 58 monthly sales files), and you will replace this single-file sales query with the combined folder.

## Stretch goals

1. Add a second card showing total **Quantity** (units sold). — *Answer:* Click blank canvas, choose **Card**, drag `Quantity` into it; set Display units to None. It reads **210,224**.
2. Change the card from revenue to the number of distinct orders. Duplicate the revenue card (Ctrl+C, Ctrl+V), drag `OrderID` into its field well in place of `LineTotal`, then click the arrow on the field in the well and choose **Count (Distinct)**. — *Answer:* **108,695** distinct orders (there are 169,502 lines because orders have 1–4 lines each).
3. Add a **Clustered bar chart** of `LineTotal` by `PromoCode`. — *Answer:* the blank (no promo code) bar is by far the largest at **$26,759,378.54**; LOYAL5 is the largest named code at **$5,160,483.19**, and BF25 the smallest at **$4,080,750.16**.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| The card reads **50.61M** instead of the full number | Display units default to Auto | Select the card, **Format visual → Callout value → Display units → None**, decimal places **2** |
| The card reads **Count of LineTotal** or a small number like 169,502 | `LineTotal` loaded as text, so the default summarization is Count | Remove the query (**Home → Transform data** is Module 3; for now, **Home → Get data** again and check the preview shows a decimal icon on `LineTotal`), or check the file was not edited and re-saved by Excel |
| The column chart shows hundreds of thin columns (one per date) instead of five years | OrderDate was placed as a plain date, not the Date Hierarchy, or Auto date/time is off | In the X-axis well, click the arrow on the field and choose **Date Hierarchy**. If that option is missing: **File → Options and settings → Options → Current file → Data Load → Auto date/time**, tick it, then reload |
| Row count is not 169,502 | The file was opened and saved in Excel (which can truncate or reformat), or a partial download | Re-copy `sales_all.csv` from `shared-data/data/L1-core`, then **Home → Refresh** |
| Dates appear as text (an "ABC" icon on `OrderDate`) | Locale or encoding mismatch in the preview | In the preview, confirm File origin is UTF-8 and the date column shows a calendar icon; the file uses ISO `yyyy-mm-dd` dates, which load correctly in any locale |
| Microsoft Store shows no Install button, or the app is missing | Store blocked by company policy, or a 32-bit / unsupported Windows build | Use the Download Center installer (Part A step 3); Power BI Desktop requires 64-bit Windows 10 or 11 |
| On a Mac, Desktop cannot see the `L1-core` folder | Files are in a shared macOS folder the VM mounts slowly or read-only | Copy the folder into the Windows file system inside the VM (for example `C:\Meridian\data`) |

## Answer key

This lab uses no DAX, M or SQL formulas: both visuals rely on the default **Sum** summarization of `LineTotal` and the automatic date hierarchy on `OrderDate`. (The stretch goal uses the field-well summarization **Count (Distinct)** on `OrderID`, also without a formula.)

Settings used, in order:

| Step | Setting |
|---|---|
| D1 | `LineTotal` → **Column tools → Format = Currency**, 2 decimals, Summarization = Sum |
| D2 | Card visual, field = `LineTotal` (Sum), **Callout value → Display units = None**, decimal places = 2 |
| D3 | Clustered column chart, X-axis = `OrderDate` (Date Hierarchy, Year level), Y-axis = `LineTotal` (Sum) |
| E | Page renamed **Revenue overview**; saved as `Meridian-L1-M01.pbix` |

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Power BI Desktop opens; Help → About shows a version |
| B | 4 view icons, 6 ribbon tabs, 3 panes located |
| C | sales_all: 169,502 rows, 13 fields |
| D1 | Sum of LineTotal = $50,613,219.96 |
| D2 | 2022 $8,207,620.96 · 2023 $9,366,952.25 · 2024 $10,465,846.94 · 2025 $11,815,659.61 · 2026 $10,757,140.20 |
| E | Meridian-L1-M01.pbix reopens with page "Revenue overview" |
| Stretch 1 | Sum of Quantity = 210,224 |
| Stretch 2 | Count (Distinct) of OrderID = 108,695 |
| Stretch 3 | (blank) $26,759,378.54; LOYAL5 $5,160,483.19; FALL10 $5,033,168.95; SPRING10 $5,017,757.78; SUMMER15 $4,561,681.34; BF25 $4,080,750.16 |
