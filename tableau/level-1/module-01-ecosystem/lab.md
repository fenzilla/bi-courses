# Lab 01: Dana's first look

**Course:** Tableau · Level 1 · Module 01
**Time:** 60–75 minutes (Part A, installation, is the variable; 15–25 minutes of it)
**Stakeholder request:** Dana Whitfield, CEO, asks: "Before the team builds anything fancy, show me how much we have sold since 2022 and how it has moved year by year."
**You will build:** a workbook with a text table showing total revenue, a yearly bar chart with labels, and a sheet that shows the difference between a discrete and a continuous date.
**Start from:** nothing. This is the first lab.
**Save as:** `Meridian-L1-M01.twbx` (Tableau Public: save to your profile as "Meridian L1 M01" and hide it)

## Before you start

- Files needed: `shared-data/data/L1-core/sales_all.csv` (169,502 rows, 13 columns). Copy it to a folder you will keep for the whole course, for example `Documents/Meridian/data/`.
- Software: Tableau Desktop 2025.x (14-day trial or Creator licence) **or** Tableau Public 2025.x (free). Steps are written for Desktop. Where Public behaves differently you will see a line starting **Tableau Public:**.
- Field names: this lab uses the raw CSV column headers exactly as they arrive (`OrderDate`, `LineTotal`, `StoreID`). Module 2 renames every field with spaces (`Order Date`, `Line Total`, `Store ID`) and all later labs use those names.
- Concepts from the lecture this lab exercises: the Start page and Text file connector (slide "The Start page"); the Data Source page and type icons; the worksheet layout: Data pane, Columns/Rows shelves, Marks card, toolbar, sheet tabs, status bar; the Marks card's Text/Label property; discrete (blue) vs continuous (green) date pills; .twb vs .twbx.

### Rejoining if you don't have the previous file

There is no previous file. You only need `sales_all.csv` and an installed copy of Tableau.

---

## Part A: Install Tableau (≈15–25 min)

Choose **one** of the two options. Both are fine for the whole of Level 1.

### Option 1: Tableau Public (free, recommended if you have no licence)

1. In a browser go to **public.tableau.com** and click **Sign Up** (top right). Create a free account with your email; you will need it to save your work.
2. Still on public.tableau.com, open the **Create** menu (top navigation) and choose **Download Tableau Public** (the page may also show the download as a button under "Tableau Public app"). Pick the Windows or Mac installer.
3. **Windows:** run the downloaded `.exe`, accept the licence, keep the default install location and click **Install**. Windows 10 or 11, 64-bit, is required.
   **Mac:** open the downloaded `.dmg`, double-click the installer package, and follow the prompts. Recent macOS versions are supported, including Apple silicon.
4. Launch **Tableau Public**. You will see the Start page. In the **Connect** pane on the left you should see **To a File** with Microsoft Excel, Text file, JSON file and others, and a short list of web sources such as Google Sheets. There is no "To a Server" list; that is expected.

### Option 2: Tableau Desktop trial (14 days) or Creator licence

1. In a browser go to **tableau.com/products/trial**, fill in the form (name, work or personal email) and download the installer for Windows or Mac.
2. **Windows:** run the `.exe` and accept the defaults. **Mac:** open the `.dmg` and run the installer.
3. Launch **Tableau Desktop**. On first run, choose **Start trial now** (or **Activate** if you have a product key or a Tableau Cloud login that includes a Creator licence). Sign in with the email you used for the trial.
4. You will see the Start page with the **Connect** pane on the left, divided into **Search for Data**, **To a File**, **To a Server** and **Saved Data Sources**.

> 📷 _Screenshot: the Start page with the Connect pane on the left, the Open area in the centre and Discover on the right._

> ✅ **Checkpoint A:** Tableau opens to the Start page and **Connect → To a File** lists **Text file**. In Tableau Desktop, **Help → About Tableau** shows version 2025.x (Tableau Public: the same menu shows "Tableau Public" and a 2025.x version). If the Start page does not appear, click the Tableau logo in the top-left corner.

---

## Part B: Connect to the sales file (≈10 min)

5. On the Start page, click **Connect → To a File → Text file**.
6. Browse to your copy of `sales_all.csv` and click **Open**. Tableau switches to the **Data Source page**.
7. Look at the page from top to bottom. On the left, under **Connections**, you see `sales_all` and below it a **Files** list showing the other files in the same folder. On the canvas at the top, one table, `sales_all.csv`. At the top right, **Live** is selected and **Filters** shows 0. At the bottom, the **data grid** shows the first rows.
8. Read the data-type icons above each column name in the grid. You want:
   - **OrderDate** and **ShipDate**: a calendar icon (Date).
   - **Quantity**, **ProductID**: a `#` icon (Number, whole).
   - **UnitPrice**, **Discount**, **LineTotal**, **LineCost**: a `#` icon (Number, decimal).
   - **OrderID**, **OrderLineID**, **CustomerID**, **StoreID**, **PromoCode**: `Abc` (String).
9. If any icon is wrong (most often `Abc` on LineTotal or on OrderDate because of regional settings), click the icon and choose the correct type from the menu: **Date** for the dates, **Number (decimal)** for the money columns.
10. Leave **Live** selected. (Tableau Public will create an extract automatically when you save; that is expected and you do not need to do anything.)
11. At the bottom of the window, click the **Sheet 1** tab (or the orange "Go to Worksheet" prompt). You are now on a worksheet.

> 📷 _Screenshot: the Data Source page with sales_all.csv on the canvas and the data grid showing a calendar icon over OrderDate and # icons over the money columns._

> ✅ **Checkpoint B:** On the worksheet, the **Data pane** on the left lists the fields of `sales_all`. Above the thin horizontal line you see dimensions including **OrderDate**, **ShipDate**, **StoreID**, **CustomerID**, **PromoCode**; below the line you see measures including **LineTotal**, **LineCost**, **Quantity**, **UnitPrice**, **Discount**, plus Tableau's own **sales_all.csv (Count)**. **ProductID** will appear as a measure because it is numeric; that is normal, and Module 2 fixes it when it tidies the data source.

---

## Part C: Total revenue in a text table (≈10 min)

12. In the **Data pane**, drag **LineTotal** and drop it on the **Text** button of the **Marks card** (the button labelled **Text** with an "Abc"-style icon; the Marks card sits to the left of the view, under the Pages and Filters shelves). A single number appears in the view and the pill on the Marks card reads **SUM(LineTotal)**.
13. Read the **status bar** in the bottom-left corner. It should say **1 mark** and show **SUM(LineTotal)** rounded to the nearest whole number, 50,613,220.
14. The number in the view is shown in Tableau's **Automatic** format, which rounds. To see the cents, set a default format on the field so that every sheet in the workbook inherits it: in the **Data pane**, right-click **LineTotal → Default Properties → Number Format…**, choose **Currency (Standard)** and click **OK**.
15. The view now reads **$50,613,219.96**.
16. Rename the sheet: double-click the **Sheet 1** tab at the bottom and type `Total Revenue`, then press Enter. The sheet title at the top of the view updates to match.

> 📷 _Screenshot: a worksheet with SUM(LineTotal) on the Text property of the Marks card and the single value $50,613,219.96 in the view; status bar reads 1 mark._

> ✅ **Checkpoint C:** The text table reads **$50,613,219.96**. Method: SUM of LineTotal over all 169,502 rows, no filters. If you see a different number, go back to the Data Source page and check that LineTotal is a decimal number, not a string, and that the Filters count at the top right is still 0.

---

## Part D: Revenue by year as a bar chart (≈15 min)

17. Create a new sheet: click the **New Worksheet** button at the bottom (the first of the three small icons to the right of the sheet tabs; it shows a sheet with a plus sign). You can also use **Worksheet → New Worksheet**.
18. Drag **OrderDate** from the Data pane to the **Columns** shelf. The pill reads **YEAR(OrderDate)** and is **blue**: a discrete date. Five column headers appear: 2022, 2023, 2024, 2025, 2026.
19. Drag **LineTotal** to the **Rows** shelf. The pill reads **SUM(LineTotal)** and is **green**. The **Marks card** type is **Automatic** and Tableau draws **five vertical bars**.
20. Turn on labels: on the toolbar click **Show Mark Labels** (the "T" icon), or on the Marks card click **Label** and tick **Show mark labels**. Because you set a default number format in Part C, the labels show dollars and cents.
21. Read the five labels and compare them with the table below.
22. If the labels are cut off, use the **Fit** dropdown on the toolbar (it reads **Standard**) and choose **Entire View**.
23. Rename the sheet `Revenue by Year`.

| Year | SUM(LineTotal) |
|---|---|
| 2022 | $8,207,620.96 |
| 2023 | $9,366,952.25 |
| 2024 | $10,465,846.94 |
| 2025 | $11,815,659.61 |
| 2026 | $10,757,140.20 (January to October only) |

> 📷 _Screenshot: five labelled bars rising from 2022 to 2025 then a shorter 2026 bar; the Columns shelf holds the blue YEAR(OrderDate) pill and the Rows shelf the green SUM(LineTotal) pill._

> ✅ **Checkpoint D:** The status bar reads **5 marks**, and the 2025 bar is labelled **$11,815,659.61**. Method: SUM of LineTotal grouped by YEAR(OrderDate). The 2026 bar is lower than 2025 because the data ends on 31 October 2026, not because sales fell; Dana will ask, so be ready to say so.

---

## Part E: Discrete vs continuous dates (≈10 min)

24. Duplicate the sheet so you keep the bar chart: right-click the **Revenue by Year** tab → **Duplicate**. Rename the copy `Discrete vs Continuous`.
25. On the **Columns** shelf, right-click the blue **YEAR(OrderDate)** pill. The menu lists date parts twice: an upper group (Year, Quarter, Month, Day, with a `#` of values) and, below a separator, a lower group (Year, Quarter, Month, Week Number, Day, with calendar-style icons). The upper group is **discrete**; the lower group is **continuous**.
26. Choose **Year** from the **lower** (continuous) group. Watch three things change at once: the pill turns **green**; the five headers become a single **axis** labelled OrderDate with year tick marks; and the **Marks card** type, still **Automatic**, now draws a **line** instead of bars.
27. Hover over a point on the line. The tooltip shows the year and the same SUM(LineTotal) value as the bar it replaced. The numbers did not change; only how Tableau draws them.
28. Force bars on a continuous axis to see the difference between mark type and pill type: on the Marks card, change the type dropdown from **Automatic** to **Bar**. Thin bars appear at the year positions on the axis. Set it back to **Automatic**.
29. Now switch back: right-click the green pill → **Year** from the **upper** (discrete) group. The pill turns blue, headers return, bars return.
30. Finish with the pill set to the **continuous** Year (green, line chart), so the sheet shows the alternative Dana did not get. Leave the `Revenue by Year` sheet as bars.

> 📷 _Screenshot: the same five yearly values drawn as a line over a continuous OrderDate axis, green pill on Columns._

> ✅ **Checkpoint E:** With the pill green, the status bar still reads **5 marks** and hovering the 2025 point shows **$11,815,659.61**. Blue pill = headers and bars; green pill = axis and a line. Same five numbers.

---

## Part F: Save the workbook (≈5 min)

### Tableau Desktop

31. **File → Save As…**. In the dialog, change **Save as type** (Windows) or the file format dropdown (Mac) from **Tableau Workbook (*.twb)** to **Tableau Packaged Workbook (*.twbx)**.
32. Name the file `Meridian-L1-M01` and save it in your Meridian folder. The result is `Meridian-L1-M01.twbx`, roughly 15 MB, because the CSV is packaged inside.
33. Confirm the title bar now shows `Meridian-L1-M01`.

### Tableau Public

31. **File → Save to Tableau Public As…**. Sign in with your Tableau Public account when prompted.
32. Name the workbook `Meridian L1 M01` and click **Save**. Tableau Public converts the connection to an extract and uploads the workbook; the viz then opens in your browser.
33. In the browser, hide the viz so it does not appear in your public gallery: open the viz's settings (the toggle labelled **Show Viz on Profile**, reached from the viz page's edit or settings controls) and turn it **off**. The viz remains reachable by its link and in your **My Profile** page when you are signed in, which is all the next lab needs.
34. Optional, recommended: with the viz open in the browser, use the **Download** button and choose **Tableau Workbook** to keep a local `.twbx` copy as well.

> ✅ **Checkpoint F:** Desktop: a file `Meridian-L1-M01.twbx` exists and is several megabytes, not a few kilobytes (a few kilobytes means you saved a `.twb`). Public: "Meridian L1 M01" appears under **My Profile** when signed in and is marked hidden. Close Tableau, reopen the file (Desktop) or open the viz and choose **Edit** (Public), and confirm all three sheets are there.

---

## Wrap-up

- Saved: `Meridian-L1-M01.twbx` (or the hidden Public viz "Meridian L1 M01").
- What you built: a `Total Revenue` text table ($50,613,219.96); a `Revenue by Year` labelled bar chart with five bars; a `Discrete vs Continuous` sheet that shows the same values as a line on a time axis.
- What's next: Module 2 opens this workbook, builds the **Meridian Sales** data source (a wildcard union of the 58 files in `sales_monthly/` related to the Products, Stores, Customers and Dates tables), renames every field with spaces, creates an extract, and then removes the three sheets and the `sales_all` data source you built here. Everything from Module 3 onward uses Meridian Sales.

## Stretch goals

1. **Show the five yearly values as a text table instead of bars.** — *Answer:* On a new sheet, drag OrderDate to Columns (discrete YEAR) and LineTotal to the **Text** property of the Marks card. You get one row of five numbers. Or, on the bar sheet, change the Marks card type to **Text**. Either way the status bar reads 5 marks and the values match the Part D table.
2. **Swap the axes so the years run down the left side.** — *Answer:* On the `Revenue by Year` sheet, click **Swap Rows and Columns** on the toolbar (or press Ctrl+W on Windows, Cmd+W on Mac). YEAR(OrderDate) moves to Rows, SUM(LineTotal) to Columns, and the bars become horizontal. Undo to restore.
3. **Find how many order lines there are without any calculation.** — *Answer:* Drag **sales_all.csv (Count)** from the bottom of the Data pane to the Text property on a new sheet. It reads **169,502**, one per row in the file. In Module 4 you learn COUNT and COUNTD properly; COUNTD(CustomerID) will give 22,726.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| LineTotal shows as `Abc` and dragging it to Text gives a list of values, not a sum | Regional settings use a comma as the decimal separator, so Tableau read the column as text | On the Data Source page click the `Abc` icon over LineTotal → **Number (decimal)**. If it still fails, right-click the connection → **Text File Properties** and set the locale to English (United States) |
| OrderDate shows as `Abc` and dropping it on Columns lists every date | Date not recognised | Data Source page: click the icon over OrderDate → **Date** |
| The text table shows `50,613,220` with no cents | Automatic number format rounds | Data pane: right-click LineTotal → **Default Properties → Number Format → Currency (Standard)** |
| Dropping OrderDate on Columns gave a line, not bars | The pill is green (continuous) | Right-click the pill → choose **Year** from the upper, discrete group; the pill turns blue |
| Tableau Public: no "Save As" menu item, cannot save to disk | Tableau Public only saves to your profile | Use **File → Save to Tableau Public As…**, then download the `.twbx` from the browser if you want a local copy |
| Saved file is only a few KB | You saved a `.twb`, which does not include the data | **File → Save As…** again and choose **Tableau Packaged Workbook (*.twbx)** |

## Answer key

No calculated fields are created in this lab. Field placements, in order:

```text
Sheet "Total Revenue":        Marks card Text  = SUM(LineTotal)
                              LineTotal default number format = Currency (Standard)
Sheet "Revenue by Year":      Columns = YEAR(OrderDate) [discrete, blue]
                              Rows    = SUM(LineTotal)  [continuous, green]
                              Marks   = Automatic (Bar), Show mark labels on
Sheet "Discrete vs Continuous": Columns = YEAR(OrderDate) [continuous, green]
                              Rows    = SUM(LineTotal)
                              Marks   = Automatic (Line)
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Start page shows Connect → To a File → Text file; version 2025.x |
| B | Data pane lists dimensions above the line (OrderDate, StoreID, ...) and measures below (LineTotal, Quantity, ...) |
| C | Text table = **$50,613,219.96**; status bar 1 mark |
| D | 5 marks; 2022 $8,207,620.96 · 2023 $9,366,952.25 · 2024 $10,465,846.94 · 2025 $11,815,659.61 · 2026 $10,757,140.20 |
| E | Same five values as a line on a continuous axis; still 5 marks |
| F | `Meridian-L1-M01.twbx` several MB (Desktop) or hidden viz "Meridian L1 M01" on your profile (Public) |
