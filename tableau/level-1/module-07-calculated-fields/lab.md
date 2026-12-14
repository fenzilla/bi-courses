# Lab 07: Calculated fields I

**Course:** Tableau · Level 1 · Module 07
**Time:** 75 minutes (Part A 15 · Part B 15 · Part C 25 · Part D 20)
**Stakeholder request:** Lena Okafor, Finance Controller, asks: "I keep rebuilding the same numbers by hand every month. Give me one workbook with reusable fields for shipping lead time, discounting, price bands, season, customer age and our October fiscal year, and prove each one against my totals."
**You will build:** eleven calculated fields (row-level and aggregate) in a Data pane folder called **Calculations**, each verified on a small worksheet, plus the "cannot mix" error reproduced and fixed.
**Start from:** `Meridian-L1-M06.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M07.twbx`

## Before you start

- Files needed: `Meridian-L1-M06.twbx`. For rejoining: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv`.
- Concepts from the lecture this lab exercises, in order: the calculation editor and comments (slides "Three ways to open the editor", "Anatomy of the editor", "Your first calculation, with a comment", "Three kinds of calculation (plus one for Level 2)"); row-level vs aggregate and the "cannot mix" error ("Row-level vs aggregate calculations", "The error everyone meets once", "SUM([A]) / SUM([B]) is not SUM([A] / [B])", "Reading pills to know which kind you have"); date, logical, string and type-conversion functions ("Number functions" through "Type conversion", including "Date functions", "Logical functions: IF, CASE, IIF" and "Nulls and Booleans"); ad-hoc calcs, default number formats and folders ("Ad-hoc calculations: try before you commit", "Default number format on a calculation", "Organizing calculations into folders").
- Field names below are the spaced names from Module 02 (`[Order Date]`, `[Unit Price]`, `[Store ID]`, `[Line Total]`, `[Birth Date]`). If you rejoin, rename the fields the same way first; autocomplete in the editor shows you what exists. `[Store ID]` is the Sales table's copy; if you hid it in Module 3, unhide it (Data pane ▾ → Show Hidden Fields) or use the Stores table's `[Store ID]`, which gives the same result.
- All calculations are also in `snippets/calculations.txt`. Typing them yourself is the point of this lab; copy only if you get stuck.
- **Tableau Public users:** everything in this lab works identically. Save to your profile as "Meridian L1 M07" and hide it from your public gallery.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `sales_all.csv`.
2. On the Data Source page, drag `products.csv`, `stores.csv` and `customers.csv` onto the canvas one at a time to create **relationships** (the orange "noodles"). Confirm the keys: `ProductID` ↔ `ProductID`, `StoreID` ↔ `StoreID`, `CustomerID` ↔ `CustomerID`. Rename the data source **Meridian Sales** and rename the fields with spaces as in the Module 2 rename table (`Order Date`, `Ship Date`, `Order ID`, `Order Line ID`, `Line Total`, `Line Cost`, `Unit Price`, `Store ID`, `Customer ID`, `Product ID`, `Birth Date`, `Promo Code`).
3. Go to Sheet 1. Drag **Line Total** to Text; the single number must read **50,613,219.96**. If it does, you are ready. You will not have Gross Margin and Margin % from Module 05; create them now, exactly as Module 5 did (both are aggregate calculations):

```tableau
// Gross Margin
SUM([Line Total]) - SUM([Line Cost])
```

```tableau
// Margin %
[Gross Margin] / SUM([Line Total])
```

You will also lack the Module 6 `Select Measure` parameter and `Selected Measure` calculation; this lab only counts them in the folder at the end, so the folder will hold 13 fields instead of 14.

---

## Part A: The editor and your first date calculation (≈15 min)

1. Open `Meridian-L1-M06.twbx`. Right-click any sheet tab → **New Worksheet**.
2. **Analysis → Create Calculated Field**. The calculation editor opens with the name box at the top, the formula area in the middle and the status line at the bottom left.
3. In the name box type `Order Lead Time (days)`.
4. In the formula area type the calculation below. Type slowly: after you type `[` an autocomplete list appears; press **Tab** or **Enter** to accept a suggestion. Lines beginning with `//` are comments; Tableau ignores them.

```tableau
// Days between the order and the shipment.
// Store sales ship the same day, so this is 0 for stores.
DATEDIFF('day', [Order Date], [Ship Date])
```

5. Click the small **▸** arrow on the right edge of the editor to open the **function reference**. Pick **Date** in the dropdown and click **DATEDIFF** to read its syntax. Close the pane with the same arrow.
6. Check the status line reads **The calculation is valid.** Click **OK**.
7. In the Data pane, find the new field. It has a small **=** before its **#** icon: that marks a calculated field. Hover over it to see the formula in a tooltip.
8. Drag **Order Lead Time (days)** to **Text** on the Marks card. Drag **Channel** (from the Stores table) to **Rows**.
9. The pill reads `SUM(Order Lead Time (days))`, which is meaningless here. Right-click the pill → **Measure → Average**.
10. Rename the sheet (double-click the tab) to `Lead Time by Channel`.

> 📷 _Screenshot: the calculation editor with the DATEDIFF formula, two comment lines above it, and "The calculation is valid." in the status line._

> ✅ **Checkpoint A:** The sheet shows **Online 2.29** and **Store 0.00** (Average of Order Lead Time). Method: mean of `ShipDate − OrderDate` in days over all 169,502 lines, grouped by store channel; the Online figure is the "Average WEB ship lag" in `REFERENCE_NUMBERS.md`. If Store is not exactly 0, your Channel field is not from the Stores table, or the relationship to Stores is on the wrong key.

## Part B: Row-level flags and a row-level amount (≈15 min)

A comparison on its own is a complete calculation. Tableau files the True/False result under **Dimensions**.

11. **Analysis → Create Calculated Field**. Name: `Is Discounted`. Formula:

```tableau
[Discount] > 0
```

12. Click **OK**. Note that the field appears in the Data pane with a **T|F** icon in the Dimensions area.
13. Create another: name `Is Online`, formula:

```tableau
[Store ID] = "WEB"
```

14. Create a row-level dollar amount. Name: `Discount Amount`. Formula:

```tableau
// Dollars given away on this line, before rounding.
[Quantity] * [Unit Price] * [Discount]
```

   This one has no aggregate function, so Tableau treats it like any measure: it computes the value on every row and lets you choose SUM, AVG, etc. on the shelf.

15. New worksheet. Drag **Is Discounted** to **Rows**, **Is Online** to **Columns**, and **Order Line ID** to **Text**. The pill defaults to `CNT(Order Line ID)` or `CNTD(…)`; if not, right-click → **Measure → Count**.
16. Drag **Discount Amount** onto the Marks card **Text** as well; it defaults to `SUM`. Rename the sheet `Discount Flags`.
17. Right-click **Discount Amount** in the Data pane → **Default Properties → Number Format… → Currency (Standard)**. Click OK; the sheet re-formats immediately.

> 📷 _Screenshot: a 2×2 text table with True/False on both axes, line counts and discount dollars in each cell._

> ✅ **Checkpoint B:** Row **True** (discounted) totals **91,627** lines and row **False** totals **77,875** lines (169,502 together). Column **True** (online) totals **73,590** lines. The grand total of SUM(Discount Amount) is **$3,982,066.65**. Method (Python/pandas on `sales_all.csv`): `(Quantity*UnitPrice*Discount).sum()`; counts are `(Discount>0).sum()` and `(StoreID=="WEB").sum()`. Note: gross sales `SUM(Quantity×UnitPrice)` = $54,595,408.07, and gross minus discount is **$50,613,341.42**, which is **$121.46 more than revenue** ($50,613,219.96) because each `LineTotal` was rounded to cents in the source file. That tiny gap is expected; mention it to Lena rather than "fixing" it.

## Part C: IF and CASE bands (≈25 min)

18. **Analysis → Create Calculated Field**. Name: `Price Band`. Formula (order matters: IF stops at the first true condition, so go from smallest to largest):

```tableau
IF [Unit Price] < 50 THEN "Under $50"
ELSEIF [Unit Price] < 150 THEN "$50–150"
ELSEIF [Unit Price] < 500 THEN "$150–500"
ELSE "$500+"
END
```

19. Before clicking OK, **delete the word `END`** and watch the status line turn into a red triangle. Click the triangle and read the message. Put `END` back; the status returns to **The calculation is valid.** Click **OK**.
20. New worksheet. **Price Band** to **Rows**, **Order Line ID** to **Text** as **Count** (`CNT`). Rename the sheet `Lines by Price Band`.
21. The bands sort alphabetically (`$150–500`, `$50–150`, `$500+`, `Under $50`). Fix it: drag the row headers into the order Under $50, $50–150, $150–500, $500+ (manual sort).

> ✅ **Checkpoint C1:** Line counts per band are **Under $50 = 19,217**, **$50–150 = 52,156**, **$150–500 = 80,341**, **$500+ = 17,788** (sum 169,502). Method (pandas): `pd.cut(UnitPrice, [0,50,150,500,inf], right=False)` then `value_counts()`; no line has a Unit Price of exactly 50, 150 or 500, so boundary handling does not matter here (min 15.62, max 1,514.99).

22. Create `Season`. CASE compares one expression against exact values, so write all twelve months out:

```tableau
// Meteorological seasons on the order month.
CASE DATEPART('month', [Order Date])
    WHEN 12 THEN "Winter"
    WHEN 1 THEN "Winter"
    WHEN 2 THEN "Winter"
    WHEN 3 THEN "Spring"
    WHEN 4 THEN "Spring"
    WHEN 5 THEN "Spring"
    WHEN 6 THEN "Summer"
    WHEN 7 THEN "Summer"
    WHEN 8 THEN "Summer"
    WHEN 9 THEN "Fall"
    WHEN 10 THEN "Fall"
    WHEN 11 THEN "Fall"
END
```

23. New worksheet. **Season** to **Columns**, **Line Total** to **Rows** (SUM). You get four bars. Drag the column headers into the order Winter, Spring, Summer, Fall. Rename the sheet `Revenue by Season`.
24. Add **Category** to **Color** and notice which categories make Summer the tallest bar.

> 📷 _Screenshot: four bars, Summer clearly tallest, stacked by Category with Water Sports dominating Summer._

> ✅ **Checkpoint C2:** SUM(Line Total) by Season: **Winter $9,204,973.88**, **Spring $12,050,084.35**, **Summer $19,141,898.23**, **Fall $10,216,263.50** (total $50,613,219.96). Method (pandas): map `OrderDate.dt.month` to season with the same 12/1/2, 3/4/5, 6/7/8, 9/10/11 grouping, then `groupby(season).LineTotal.sum()`.

25. Create `Customer Age at Order`:

```tableau
// Counts year boundaries crossed, so it can be one year high before the birthday.
DATEDIFF('year', [Birth Date], [Order Date])
```

   `Birth Date` is in the Customers table. DATEDIFF with `'year'` counts calendar-year boundaries, not full years lived, so a customer born in December 1990 ordering in March 2025 shows 35, not 34. Finance accepts this approximation; the note in the comment makes it explicit.

26. Create `Age Band`. This one references the calculation you just made, which is fine: calcs can use other calcs.

```tableau
IF [Customer Age at Order] < 25 THEN "Under 25"
ELSEIF [Customer Age at Order] < 35 THEN "25–34"
ELSEIF [Customer Age at Order] < 45 THEN "35–44"
ELSEIF [Customer Age at Order] < 55 THEN "45–54"
ELSEIF [Customer Age at Order] < 65 THEN "55–64"
ELSE "65+"
END
```

27. New worksheet. **Age Band** to **Rows**, **Customer Age at Order** to **Text**, then right-click the pill → **Measure → Average**. Drag **Order Line ID** (Count) onto Text too. Rename the sheet `Age Bands`.
28. Show the grand total: **Analysis → Totals → Show Column Grand Totals**.

> ✅ **Checkpoint C3:** The grand total row shows **AVG(Customer Age at Order) = 46.11** over 169,502 lines. Per band: Under 25 → 20,371 lines (avg 20.98); 25–34 → 30,041 (29.50); 35–44 → 29,947 (39.54); 45–54 → 28,920 (49.57); 55–64 → 30,161 (59.45); 65+ → 30,062 (69.58). Method (pandas): `OrderDate.dt.year − BirthDate.dt.year` per line (the same year-boundary rule DATEDIFF uses), then `mean()` and `pd.cut` into the bands above. Ages range 16–76 and no customer has a missing birth date.

## Part D: Aggregate calculations, the error, and housekeeping (≈20 min)

29. New worksheet. **Double-click an empty area of the Rows shelf**. A text box appears on the shelf. Type the formula below and press **Enter**. This is an *ad-hoc calculation*: it exists only on this shelf.

```tableau
SUM([Line Total]) / COUNTD([Order ID])
```

30. The number appears as a single bar. Drag the new pill from the Rows shelf **into the Data pane**; Tableau asks for a name. Type `Average Order Value` and press Enter. It is now a saved calculated field. Notice its pill reads **AGG(Average Order Value)**: the aggregation is built in and the Measure submenu offers no alternatives.
31. Right-click **Average Order Value** in the Data pane → **Default Properties → Number Format… → Currency (Standard)**.
32. Do the same for **Margin %**: **Default Properties → Number Format… → Percentage**, 2 decimal places, if Module 5 did not already set it. (Gross Margin and Margin % were created in Module 05 and travelled with the workbook.)
33. Drag **Average Order Value** to **Text** on a clean sheet; drag **Margin %** next to it. Rename the sheet `Finance KPIs`.

> ✅ **Checkpoint D1:** **Average Order Value = $465.64** and **Margin % = 46.02%** (both in `REFERENCE_NUMBERS.md`). Method: $50,613,219.96 ÷ 108,695 distinct orders; ($50,613,219.96 − $27,320,441.90) ÷ $50,613,219.96.

34. Create `Order Year Label`. Meridian's fiscal year starts 1 October, so October–December belong to the *next* fiscal year. `STR` is required because you cannot join text to a number with `+`.

```tableau
// Meridian's fiscal year starts 1 October: Oct 2025 belongs to FY2026.
"FY" + STR(
    IF DATEPART('month', [Order Date]) >= 10
    THEN YEAR([Order Date]) + 1
    ELSE YEAR([Order Date])
    END
)
```

35. New worksheet. **Order Year Label** to **Rows**, **Line Total** to **Text** (SUM). Rename the sheet `Revenue by Fiscal Year`.

> ✅ **Checkpoint D2:** **FY2026 = $12,961,664.15** (from `REFERENCE_NUMBERS.md`: Oct 2025–Sep 2026). You will also see FY2022 (Jan–Sep 2022 only) = $6,080,399.80 and FY2027 (Oct 2026 only) = $786,398.48. Method (pandas): `np.where(month >= 10, year + 1, year)`, group, sum.

36. Now reproduce the error on purpose. **Analysis → Create Calculated Field**, name `Share of Revenue`, and type exactly:

```tableau
[Line Total] / SUM([Line Total])
```

37. The status line shows a red triangle. Click it. The message is **Cannot mix aggregate and non-aggregate arguments with this function.** `[Line Total]` is one value per row; `SUM([Line Total])` is one value per mark. Tableau cannot divide a list by a single number inside one formula.
38. Fix it by making both sides aggregate:

```tableau
SUM([Line Total]) / SUM([Line Total])
```

   The status line is valid again. Click **OK**. On a sheet this returns **1** for every mark, which is correct but useless: a true percent of total needs a *table calculation*, which is Module 08. Keep the field anyway; Module 08 edits it.

39. Organize. Click the **▾** at the top right of the Data pane. If the pane is grouped by table, choose **Group by Folder**.
40. Right-click **Order Lead Time (days)** → **Folders → Create Folder…**. Name it `Calculations`.
41. Drag every calculated field into the folder: Gross Margin, Margin %, Selected Measure, Order Lead Time (days), Is Discounted, Is Online, Discount Amount, Price Band, Season, Customer Age at Order, Age Band, Average Order Value, Order Year Label, Share of Revenue. (Alternatively right-click each → **Folders → Add to Folder → Calculations**.)
42. Right-click **Order Lead Time (days)** → **Default Properties → Number Format… → Number (Custom)**, 2 decimal places, suffix ` days`.

> 📷 _Screenshot: the Data pane grouped by folder, with a "Calculations" folder expanded showing fourteen fields, each with the = prefix._

> ✅ **Checkpoint D3:** The Data pane has a folder **Calculations** containing **14** calculated fields, and the `Lead Time by Channel` sheet now reads **2.29 days** and **0.00 days**.

## Wrap-up

- **File → Save As** → `Meridian-L1-M07.twbx` (Tableau Packaged Workbook). On Tableau Public: **File → Save to Tableau Public As…** → "Meridian L1 M07", then hide it from your profile.
- What you built: 11 new calculated fields across all five function families, two of them aggregate (`Average Order Value`, `Share of Revenue`), the rest row-level; 7 verification sheets; default number formats on 4 fields; one tidy folder.
- What's next: Module 08 opens this file, turns `Share of Revenue` into a real percent-of-total table calculation, and uses `Order Year Label` and `Season` as partitions for running totals and year-over-year change.

## Stretch goals

1. **Category code from the SKU.** Create `SKU Category Code = SPLIT([SKU], '-', 2)` and build a sheet of Category Code × Category with a count of lines. — *Answer:* seven one-to-one pairs: ACC → Accessories (24,886 lines), APP → Apparel (27,737), CAM → Camping (22,893), CLI → Climbing (23,744), FOO → Footwear (24,763), HIK → Hiking (23,671), WAT → Water Sports (21,808). The code is a clean proxy for Category.
2. **Promo label without blanks.** `Promo Label = IFNULL([Promo Code], "No promo")`, then count lines by Promo Label. — *Answer:* "No promo" = 84,591 lines (the `(none)` row in the promo table of `REFERENCE_NUMBERS.md`); the five codes are unchanged.
3. **Weekend flag.** `Is Weekend Order = DATEPART('weekday', [Order Date]) IN (1, 7)` (Tableau's default week starts Sunday = 1). Revenue True vs False? — *Answer:* weekend **$17,844,457.31** (59,635 lines) vs weekday **$32,768,762.65**. Two of seven days produce 35% of revenue: the "weekend lift" the data dictionary promised. If your numbers are swapped or off, check the data source's **Date Properties → Week start** (right-click the data source → Date Properties…).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Red triangle: "Cannot mix aggregate and non-aggregate arguments with this function" | A row-level field and an aggregate in one expression | Aggregate the row-level side (`SUM(...)`) or wrap text/date fields in `ATTR(...)`; see Part D step 38 |
| Red triangle: "Expected 'END' to match 'IF'" or similar | Missing `END`, or `ELSEIF` typed as `ELSE IF` | Every `IF` and `CASE` closes with one `END`; `ELSEIF` is one word |
| Red triangle: "Reference to undefined field [Order Date]" | Field name differs (e.g. `OrderDate`) or the table is not related | Drag the field from the Data pane into the formula instead of typing it |
| Red triangle: "Expected type string, found integer" when concatenating | `+` between text and a number | Wrap the number in `STR(...)` (Part D step 34) |
| Checkpoint A shows Store ≠ 0 or Online ≠ 2.29 | `Channel` taken from the wrong table, or SUM instead of AVG | Use Channel from the Stores table; right-click the pill → Measure → Average |
| Price Band or Season appears under Measures, or bars will not reorder | Tableau classified the string calc as a measure (rare) or the sort is by field | Drag the field to Dimensions; use **Sort → Manual** or drag headers |
| "Create Folder" is missing from the Folders submenu | Data pane is grouped by data source table | Data pane ▾ → **Group by Folder**, then retry |

## Answer key

All formulas used in this lab, in order (also in `snippets/calculations.txt`):

```tableau
// Order Lead Time (days)
// Days between the order and the shipment.
// Store sales ship the same day, so this is 0 for stores.
DATEDIFF('day', [Order Date], [Ship Date])

// Is Discounted
[Discount] > 0

// Is Online
[Store ID] = "WEB"

// Discount Amount
[Quantity] * [Unit Price] * [Discount]

// Price Band
IF [Unit Price] < 50 THEN "Under $50"
ELSEIF [Unit Price] < 150 THEN "$50–150"
ELSEIF [Unit Price] < 500 THEN "$150–500"
ELSE "$500+"
END

// Season
CASE DATEPART('month', [Order Date])
    WHEN 12 THEN "Winter"
    WHEN 1 THEN "Winter"
    WHEN 2 THEN "Winter"
    WHEN 3 THEN "Spring"
    WHEN 4 THEN "Spring"
    WHEN 5 THEN "Spring"
    WHEN 6 THEN "Summer"
    WHEN 7 THEN "Summer"
    WHEN 8 THEN "Summer"
    WHEN 9 THEN "Fall"
    WHEN 10 THEN "Fall"
    WHEN 11 THEN "Fall"
END

// Customer Age at Order
DATEDIFF('year', [Birth Date], [Order Date])

// Age Band
IF [Customer Age at Order] < 25 THEN "Under 25"
ELSEIF [Customer Age at Order] < 35 THEN "25–34"
ELSEIF [Customer Age at Order] < 45 THEN "35–44"
ELSEIF [Customer Age at Order] < 55 THEN "45–54"
ELSEIF [Customer Age at Order] < 65 THEN "55–64"
ELSE "65+"
END

// Average Order Value (created ad hoc, then saved)
SUM([Line Total]) / COUNTD([Order ID])

// Order Year Label
"FY" + STR(
    IF DATEPART('month', [Order Date]) >= 10
    THEN YEAR([Order Date]) + 1
    ELSE YEAR([Order Date])
    END
)

// Share of Revenue — broken version (does not validate):
// [Line Total] / SUM([Line Total])
// Share of Revenue — fixed version (returns 1; becomes a table calc in Module 08):
SUM([Line Total]) / SUM([Line Total])

// Stretch goals
SPLIT([SKU], '-', 2)
IFNULL([Promo Code], "No promo")
DATEPART('weekday', [Order Date]) IN (1, 7)
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | AVG lead time: Online 2.29 days, Store 0.00 days |
| B | Discounted lines 91,627 / not 77,875; online lines 73,590; SUM(Discount Amount) $3,982,066.65 |
| C1 | Price Band lines: Under $50 19,217 · $50–150 52,156 · $150–500 80,341 · $500+ 17,788 |
| C2 | Season revenue: Winter $9,204,973.88 · Spring $12,050,084.35 · Summer $19,141,898.23 · Fall $10,216,263.50 |
| C3 | AVG(Customer Age at Order) = 46.11; bands 20,371 / 30,041 / 29,947 / 28,920 / 30,161 / 30,062 lines |
| D1 | Average Order Value $465.64; Margin % 46.02% |
| D2 | FY2026 revenue $12,961,664.15 |
| D3 | Folder "Calculations" with 14 fields; lead time formatted "2.29 days" |
