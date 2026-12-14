# Lab 09: The slow report

**Course:** Power BI · Level 2 · Module 09
**Time:** 90 minutes (Parts A–C ≈ 50 min, Parts D–E ≈ 40 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "The analytics page takes forever after I click a slicer, the file is huge, and IT says our refresh is creeping up. Find out why and fix it without changing a single number."
**You will build:** a deliberately heavy page with six slow measures, a Performance Analyzer baseline, a smaller model (VertiPaq Analyzer), six fast measures with identical results, a DAX Studio comparison, and a cleaned-up page with an Apply all slicers button. You record before and after at every step.
**Start from:** `Meridian-L2-M08.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M09.pbix`

## Before you start

- Files needed: `snippets/bad_measures.dax`, `snippets/good_measures.dax`, `snippets/sales_agg.m` (stretch). No new data files.
- Optional software: **DAX Studio** (free, daxstudio.org). Parts B and D have a fallback for students without it; follow the steps marked *Without DAX Studio*.
- Concepts from the lecture this lab exercises, in order (slide titles quoted): the three clocks and the tuning method ("Three clocks: refresh, query, render", "Symptoms tell you which clock", "The tuning method"), VertiPaq storage and what to remove ("From rows to compressed columns", "Four ideas that explain every size rule", "Cardinality in the Meridian Sales table", "What to remove or change in the model", "Measures versus columns, and the auto date/time trap"), Performance Analyzer ("Performance Analyzer in five steps", "Recording the Module 8 analytics page"), DAX Studio and FE vs SE ("DAX Studio: what each window tells you", "Reading an xmSQL fragment", "Formula engine versus storage engine"), anti-patterns and fixes ("Anti-pattern and fix", "Worked example: top product revenue", "Patterns that hurt beyond the measure"), report hygiene and the Optimize ribbon ("Visual-level tips", "Report level and model level", "The Optimize ribbon"), aggregations ("Scaling beyond today: a Level 3 preview", stretch).
- Keep a text file or notebook open. You will fill in the **Results table** in Part C and the **Model size table** in Part B.
- Timings vary by machine. Look for order-of-magnitude changes and consistent direction, not exact milliseconds. Your numbers will differ from your neighbour's.

### Rejoining if you don't have the previous file

1. Open Power BI Desktop. **Home → Get data → Text/CSV**, load `products.csv`, `stores.csv`, `customers.csv`, `dates.csv`, `sales_all.csv` from `shared-data/data/L1-core/` and `returns.csv` from `shared-data/data/L2-analyst/`. Rename queries to `Products`, `Stores`, `Customers`, `Dates`, `Sales`, `Returns`. **Close & Apply**.
2. In **Model view**, create one-to-many relationships: `Sales[ProductID]` → `Products[ProductID]`, `Sales[StoreID]` → `Stores[StoreID]`, `Sales[CustomerID]` → `Customers[CustomerID]`, `Sales[OrderDate]` → `Dates[Date]`, `Returns[ProductID]` → `Products[ProductID]`, `Returns[StoreID]` → `Stores[StoreID]`, `Returns[ReturnDate]` → `Dates[Date]`. All single direction. Do not relate Returns to Sales (Module 01's rule: facts relate only to dimensions).
3. Select `Dates`, **Table tools → Mark as date table**, column `Date`.
4. **Home → Enter data**, name the table `_Measures`, **Load**. Create `Total Revenue = SUM ( Sales[LineTotal] )`, `Total Cost = SUM ( Sales[LineCost] )`, `Gross Margin = [Total Revenue] - [Total Cost]` in `_Measures`.
5. Add a blank page named **Analytics**. You will not have Module 8's AI visuals, which is fine for this lab.

Check: a card with `Total Revenue` reads **$50,613,219.96** and `Sales` shows 169,502 rows in Table view.

---

## Part A: Build the heavy page and record a baseline (≈15 min)

You are going to make the report worse on purpose. This gives you a baseline bad enough that every fix is visible.

1. **File → Save as** → `Meridian-L2-M09.pbix`. Work in the new file from here.
2. **File → Options and settings → Options → Current file → Data Load**. Note whether **Auto date/time** is ticked. If it is, leave it ticked for now; you will turn it off in Part B and measure the difference.
3. Add a new page: click the **+** next to the page tabs. Rename it **Slow Page** (double-click the tab).
4. In the **Data** pane select `_Measures`. **Home → New measure**. Open `snippets/bad_measures.dax` and paste the first measure:

```dax
Bad Online Revenue =
SUMX (
    FILTER ( Sales, RELATED ( Stores[Channel] ) = "Online" ),
    Sales[LineTotal]
)
```

5. Repeat step 4 for the other five Bad measures (`Bad Avg Order Value`, `Bad Customer Count`, `Bad Margin %`, `Bad Top Product Revenue`, `Bad Discounted Revenue`). Set formats in **Measure tools → Format**: Currency 2 dp for the four currency measures, Whole number for the count, Percentage 2 dp for `Bad Margin %`.
6. Add six **Card** visuals (Visualizations pane → Card), one per Bad measure. Arrange them in a row across the top.
7. Add three **Slicers**: `Stores[Region]`, `Products[Category]`, `Dates[Year]`. Leave all unselected.
8. Add a **Clustered column chart**: X-axis `Dates[MonthName]` (sort by `MonthNumber` if needed), Y-axis `Bad Online Revenue`, Legend `Dates[Year]`.
9. Add a **Matrix**: Rows `Stores[Region]` then `Stores[StoreName]`, Values `Bad Top Product Revenue`, `Bad Margin %`, `Bad Customer Count`.
10. Add a **Table** visual and drag in `Sales[OrderLineID]`, `Sales[OrderID]`, `Sales[OrderDate]`, `Sales[CustomerID]`, `Sales[ProductID]`, `Sales[Quantity]`, `Sales[LineTotal]`. Turn off **Totals** (Format pane → Totals). Make it tall. This is the 169,502-row "data export" visual that Marcus's team actually asked for once.
11. You now have 12 visuals (6 cards, 3 slicers, 1 column chart, 1 matrix, 1 table). Count them.

> 📷 _Screenshot: the Slow Page with six cards across the top reading $21,886,208.83, $465.64, 22,726, 46.02%, $803,626.14 and $25,574,280.16, three slicers, a column chart, a matrix and a very tall table._

12. **View → Performance analyzer**. Click **Start recording**, then **Refresh visuals**. Wait until every spinner stops.
13. Click the **Duration (ms)** header to sort descending. Expand the top three entries and note the split between **DAX query**, **Visual display** and **Other**.
14. Record the **DAX query** ms for each of the six cards, the matrix and the table in the *Before* column of the Results table (Part C). Also note the total time until the last visual finished.
15. Click **Export** and save the file as `perf_before.json` next to your .pbix. Click **Copy query** on the matrix entry and paste the DAX into a text file; you will use it in Part D.
16. Click **Refresh visuals** a second time. Notice the numbers drop. This is the storage engine cache. Always use the *first* run after a change as your measurement, or clear the cache in DAX Studio.

> ✅ **Checkpoint A:** The six cards read **$21,886,208.83**, **$465.64**, **22,726**, **46.02%**, **$803,626.14** and **$25,574,280.16** (methods: Online = SUM of LineTotal where Stores.Channel = "Online"; AOV = average over 108,695 orders of the order's LineTotal sum; customers = distinct CustomerID in Sales; margin = (Revenue − Cost) / Revenue; top product = max of revenue by ProductID, the Expedition Paddle 330; discounted = SUM of LineTotal over the 91,627 lines with Discount > 0; all computed in Python over `sales_all.csv`). In Performance Analyzer the table visual and the matrix should be the two slowest entries, and `Bad Top Product Revenue` should be the slowest card.

## Part B: Shrink the model with VertiPaq Analyzer (≈20 min)

### B1. Measure the model

17. Save the file, then note its size: in File Explorer, right-click `Meridian-L2-M09.pbix` → **Properties** → Size. Write it in the Model size table below as *Before*.
18. **External Tools → DAX Studio**. It connects to the open model automatically (the connection dialog shows your .pbix name under *PBI / SSDT Model*). Click **Connect**.
19. **Advanced → View Metrics**. The **VertiPaq Analyzer** pane opens at the bottom with the **Tables** tab. Expand `Sales`.
20. Sort the columns by **Total Size** descending. Write down the five largest columns in the model, their **Cardinality** and their **Dictionary** size.

*Without DAX Studio:* in Desktop, open **Model view**, select a column, and in the **Properties** pane expand **Advanced**; there is no size shown, but you can estimate cost from cardinality: add a card with `DISTINCTCOUNT ( Sales[OrderLineID] )`, `DISTINCTCOUNT ( Sales[OrderID] )`, `DISTINCTCOUNT ( Customers[Email] )`, `DISTINCTCOUNT ( Sales[LineTotal] )`, `DISTINCTCOUNT ( Sales[Discount] )`. Rank columns by distinct count; the ranking matches VertiPaq Analyzer's size ranking closely.

> ✅ **Checkpoint B1:** The largest columns, in order, are `Sales[OrderLineID]` (cardinality 169,502), `Sales[OrderID]` (108,695), `Customers[Email]` (23,999), `Customers[CustomerID]`/`Sales[CustomerID]` (24,000 / 22,726) and `Customers[City]` (15,185). `Sales[LineTotal]` has only 1,997 distinct values and `Sales[Discount]` 7, so they are small despite being decimals. Dictionary size for OrderLineID is several megabytes; its dictionary alone is larger than every numeric column in Sales combined.

### B2. Decide what to do about OrderLineID

OrderLineID is the most expensive column in the model, but it is the one column that ties a return to its sales line: `Returns` is deliberately *not* related to `Sales` (Module 01), and Module 8's `Was Returned` calculated column uses `LOOKUPVALUE` on `Sales[OrderLineID]` and `Returns[OrderLineID]` instead. You have two options; choose one and write a one-sentence justification in your notes.

- **Option 1 (keep):** keep both `OrderLineID` columns and the LOOKUPVALUE flag. Accept the cost. The model stays simple and `Returns` stays a proper second fact table related only to the dimensions.
- **Option 2 (replace):** compute the flag in Power Query and drop the key from the Sales table:
  21. **Home → Transform data**. Select `Sales`. **Home → Merge queries**: match `Sales[OrderLineID]` to `Returns[OrderLineID]`, **Left Outer**. Expand only `ReturnID`.
  22. **Add Column → Conditional column**: name `Was Returned`, if `ReturnID` is not null then `TRUE` else `FALSE` (set type to True/False). Remove `ReturnID`.
  23. Still in `Sales`, remove `OrderLineID` (right-click → **Remove**). Leave `Returns` loaded: Return Count, Refund Amount, Return Rate and the capstone's returns measures all need it, and its own `OrderLineID` can stay (12,937 rows cost little).
  24. **Close & Apply**. Delete Module 8's DAX `Was Returned` column (it referenced `Sales[OrderLineID]` and now errors); the Power Query column of the same name replaces it, so the key influencers visual keeps working.

Both options are defensible. Option 1 is what most production models at Meridian would do while Returns analysis is active; Option 2 is right if the only question is "was this line returned".

### B3. Fix types, columns and settings

25. **Home → Transform data**. In `Sales`, check the type of `OrderDate` and `ShipDate`. They must be **Date**, not **Date/Time**. If either shows the Date/Time icon, change it to Date. Meridian's sales files carry no time component, so there is nothing to split here; the split is in the stretch goals with the web sessions table.
26. Set `Sales[LineTotal]`, `Sales[LineCost]`, `Sales[UnitPrice]`, `Products[UnitCost]`, `Products[ListPrice]` and `Returns[RefundAmount]` to **Fixed decimal number** (the `$` icon). Expect a modest saving: LineTotal has only 1,997 distinct values, so the dictionary was already small; the benefit is value encoding and exact money arithmetic.
27. In `Customers`, remove `BirthDate`, `Gender` and `MarketingOptIn` (nothing in Level 2 uses them). `Email` is the near-unique free text in this model (23,999 distinct values) and would be the next column to go, but **keep it for now**: Module 10's object-level security exercise hides exactly this column, and the capstone lets you drop it afterwards. Write it in your notes as the remaining candidate.
28. In `Sales`, remove any column no visual or measure uses. Candidates: `ShipDate` (only if you did not build the Ship Date analysis in Module 4; if you did, keep it), `UnitPrice` (LineTotal already carries the price effect; keep if a measure uses it). Do not remove `Discount`, `Quantity`, `LineCost`, `PromoCode`.
29. **Close & Apply**.
30. **File → Options and settings → Options → Current file → Data Load** → untick **Auto date/time**. Click **OK**. If any visual used an automatic date hierarchy, rebuild it on `Dates` columns.
31. Save. In File Explorer read the new file size and fill the *After* column.

| Model size | Before | After | Direction |
|---|---|---|---|
| `.pbix` size on disk | ______ MB | ______ MB | should be smaller; the biggest step is removing OrderLineID (Option 2) or turning off Auto date/time (Option 1) |
| VertiPaq Analyzer: `Sales` table size | ______ | ______ | smaller |
| VertiPaq Analyzer: largest column | Sales[OrderLineID] | ______ | OrderID if you kept the key; otherwise Returns[OrderLineID], CustomerID or OrderDate |

32. **DAX Studio → Advanced → View Metrics** again (it re-reads the model). Confirm the new largest column.

> ✅ **Checkpoint B:** The .pbix is smaller than before. The exact bytes depend on your option and your Module 8 content, so we do not quote a number; what must be true is: (a) `Sales[LineTotal]` shows **Fixed decimal number** (Currency) in Model view, (b) `Customers[BirthDate]` no longer appears in the Data pane and `Customers[Email]` is noted as the next candidate, (c) **Auto date/time** is off and no hidden `LocalDateTable_` tables appear in VertiPaq Analyzer, (d) `Total Revenue` still reads **$50,613,219.96**.

## Part C: Replace the bad measures and re-measure (≈15 min)

33. In **Report view** select `Bad Online Revenue` in the Data pane and read its formula. Now create its replacement in `_Measures` from `snippets/good_measures.dax`:

```dax
Online Revenue =
CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )
```

34. Create the remaining five good measures:

```dax
Average Order Value (X) =
AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )

Customer Count =
DISTINCTCOUNT ( Sales[CustomerID] )

Margin % =
DIVIDE ( [Gross Margin], [Total Revenue] )

Top Product Revenue =
MAXX ( VALUES ( Products[ProductID] ), [Total Revenue] )

Discounted Revenue =
CALCULATE ( [Total Revenue], Sales[Discount] > 0 )
```

Four of these already exist in a file that followed the chain, so do not duplicate them: `Online Revenue` (Level 1 Module 10 and Module 04, same formula), `Average Order Value (X)` (Module 05; the Level 1 `Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )` is a third, equally fast way to the same $465.64), `Customer Count` (Level 1) and `Margin %` (Level 1, refactored with VAR in Module 05, which is equivalent). Select each, read its formula, and only create `Top Product Revenue` and `Discounted Revenue` as new measures.

35. Place a seventh card temporarily with `Average Order Value (X)` next to `Bad Avg Order Value`. Both must read **$465.64**. Then read the warning at the bottom of `bad_measures.dax`: the variant `AVERAGEX ( Sales, CALCULATE ( SUM ( Sales[LineTotal] ), ALLEXCEPT ( Sales, Sales[OrderID] ) ) )` returns **$590.85** because it averages order totals over 169,502 lines instead of 108,695 orders. Slow and wrong are different problems; always check the number first.
36. On the Slow Page, swap one visual at a time: in the first card replace `Bad Online Revenue` with `Online Revenue`. **Performance analyzer → Refresh visuals** (first run only). Record the card's DAX query ms in the *After* column. Repeat for each card, then the matrix (replace all three Bad measures) and the column chart.
37. Fill in the Results table. Then delete the six Bad measures from `_Measures` (right-click → Delete from model) once every visual uses the good version. Keep a copy of the table in your notes; it is the evidence for Marcus.

| Measure | Bad DAX query ms (Before) | Good DAX query ms (After) | Pattern fixed |
|---|---|---|---|
| Online Revenue | | | Table filter with RELATED → boolean filter |
| Average Order Value (X) | | | Nested FILTER per order → measure in iterator |
| Customer Count | | | SUMMARIZE + COUNTROWS → DISTINCTCOUNT (small or no change expected) |
| Margin % | | | Repeated SUMs + IF → DIVIDE of measures (small change expected) |
| Top Product Revenue | | | Nested iterator over Products × Sales → context transition |
| Discounted Revenue | | | IF inside SUMX (CallbackDataID) → boolean filter |
| Matrix (3 measures × 40 stores) | | | All of the above |

> ✅ **Checkpoint C:** Every good measure returns the same value as its Bad twin: **$21,886,208.83**, **$465.64**, **22,726**, **46.02%**, **$803,626.14**, **$25,574,280.16**. `Top Product Revenue` and `Discounted Revenue` show the largest drop in DAX query ms (typically from hundreds or thousands of ms to tens). `Customer Count` and `Margin %` show little change: those were hygiene fixes, not performance fixes, and you should say so in your notes.

## Part D: DAX Studio Server Timings (≈15 min)

38. In **DAX Studio**, on the **Home** ribbon turn on **Server Timings** and **Query Plan** (the Traces group). Also click **Clear Cache** (or use **Clear Cache then Run** from the Run button's dropdown).
39. Paste and run this query. Read the **Server Timings** tab: **Total**, **FE**, **SE**, **SE Queries**, **SE Cache**.

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Stores[Region],
    "Top Product", [Bad Top Product Revenue]
)
```

If you already deleted the Bad measures in step 37, define it inline instead:

```dax
DEFINE
    MEASURE _Measures[Bad Top Product Revenue] =
        MAXX (
            Products,
            SUMX (
                FILTER ( Sales, Sales[ProductID] = Products[ProductID] ),
                Sales[LineTotal]
            )
        )
EVALUATE
SUMMARIZECOLUMNS ( Stores[Region], "Top Product", [Bad Top Product Revenue] )
```

40. Write down: Total ms, FE ms, SE ms, number of SE queries, and whether any xmSQL line contains **CallbackDataID**. Switch to the **Query Plan** tab and look at the **Records** column of the physical plan: find the largest number.
41. **Clear Cache**, then run the same query with the good measure and then with the TOPN variant from `good_measures.dax`:

```dax
EVALUATE
SUMMARIZECOLUMNS (
    Stores[Region],
    "Top Product", [Top Product Revenue],
    "Top Product TOPN",
        SUMX (
            TOPN ( 1, VALUES ( Products[ProductID] ), [Total Revenue], DESC ),
            [Total Revenue]
        )
)
```

42. Compare. Expected direction: the good version has far fewer SE queries (a handful, typically one grouped scan by ProductID and Region plus the usual small ones), lower FE time, and no CallbackDataID. The TOPN version performs similarly to the MAXX version; both let the storage engine do one grouped scan. Now also run `Bad Discounted Revenue` versus `Discounted Revenue` the same way and confirm the CallbackDataID appears only in the Bad version.

*Without DAX Studio:* use **Performance analyzer** on a one-visual page: a matrix of `Stores[Region]` by the measure. Compare DAX query ms for Bad versus good. You will not see the SE query count or CallbackDataID, but the direction and magnitude of the difference are the same evidence.

> ✅ **Checkpoint D:** All three queries return the same five rows: Online **803,626.14** (the Expedition Paddle 330 is the top product online as well as overall), and one value per physical region. The Bad version shows many more SE queries than the good one and is the only one whose xmSQL mentions CallbackDataID in the Discounted Revenue test. The Records column of the Bad plan shows a number in the hundreds of thousands (Sales materialised); the good plan's largest Records value is in the hundreds (products × regions).

## Part E: Report hygiene (≈10 min)

43. On the Slow Page, delete the 169,502-row **Table** visual. If Marcus's team needs line detail, add a **drillthrough** page later scoped to one `OrderID` (Module 9 of Level 1 covered drillthrough).
44. Replace the six cards with one **Card (new)** visual (Visualizations → *Card (new)*) holding `Online Revenue`, `Average Order Value (X)`, `Customer Count`, `Margin %`, `Top Product Revenue`, `Discounted Revenue` as six callout values. If your release does not show the new card, use a single **Multi-row card**.
45. Keep the three slicers, the column chart and the matrix. You now have 7 visuals: 1 card, 3 slicers, 1 chart, 1 matrix, plus the button you add next.
46. **Insert → Buttons → Apply all slicers** (if your Buttons gallery lists it; otherwise insert a **Blank** button and in Format → **Action** set **Type = Apply all slicers**). Place it under the slicers. The slicers now show a pending state when changed and run once when the button is clicked.
47. **Optimize → Optimization presets → Query reduction**. Read the dialog: it turns off cross-highlighting by default and adds Apply buttons to slicers and the Filters pane. Accept. Then check **File → Options → Current file → Query reduction** to see the individual settings it changed.
48. Try **Optimize → Pause visuals**, change the matrix's rows, and notice it does not re-query until **Refresh visuals** or **Resume**. Resume.
49. **Performance analyzer → Start recording → Refresh visuals**. Record the total time to last visual and compare with step 14. Rename the page **Operations Overview**.
50. Save as `Meridian-L2-M09.pbix`.

> ✅ **Checkpoint E:** The page has 7 visuals plus one button. Changing all three slicers then clicking the button sends one round of queries, not three. With Region = Online and Year = 2025 applied, `Online Revenue` reads **$5,393,310.76** (reference numbers: revenue by channel and year). The total Refresh visuals time is well below the Part A baseline.

## Wrap-up

- Save as `Meridian-L2-M09.pbix`.
- What you built: a baseline (`perf_before.json`), a smaller model with the biggest columns removed or justified, six fast measures with proven-identical results, DAX Studio evidence of FE/SE behaviour, and a seven-visual page with an Apply all slicers button.
- Write Marcus three sentences: what was slow, what you changed, what the numbers are now. Attach the Results table.
- What's next: Module 10 opens this file to add dynamic row-level security. Its tests compare filtered totals to the reference numbers, so your measures must still match.

## Stretch goals

1. **Aggregation table.** Open `snippets/sales_agg.m`. **Home → Transform data → New source → Blank query**, **Advanced Editor**, paste, name it `Sales_Agg`, **Close & Apply**. Relate `Sales_Agg[StoreID]` → `Stores[StoreID]` and `Sales_Agg[MonthStart]` → `Dates[Date]`; relate `Sales_Agg[Category]` to the Category dimension from Module 1 if you have it. Create `Revenue (Agg) = SUM ( Sales_Agg[Revenue] )` and put it next to `Total Revenue` in a matrix by Year and Region. — *Answer:* `Sales_Agg` has **15,269** rows (Month × Store × Category), 11× fewer than Sales; a Date × Store × Category grain would have 91,366 rows, only 1.9× fewer, because Meridian sells few lines per category per store per day, which is why the snippet uses month grain. `Revenue (Agg)` equals `Total Revenue` in every Year × Region cell (grand total $50,613,219.96) but cannot answer product- or customer-level questions. In Level 3 you register this table as a *user-defined aggregation* (Manage aggregations) so the engine redirects queries automatically instead of you choosing the measure.
2. **Datetime split.** Load `shared-data/data/L3-enterprise/web_sessions.csv` into a query `WebSessions`. Check `SessionStart`'s cardinality with `DISTINCTCOUNT` or VertiPaq Analyzer. Then in Power Query duplicate the column, set one copy to **Date** (`SessionDate`) and the other to **Time** (`SessionTime`), remove the original, Close & Apply, and compare. — *Answer:* `SessionStart` is near-unique across 300,000 rows; `SessionDate` has at most 670 distinct values (2025-01-01 to 2026-10-31) and `SessionTime` at most 86,400 (seconds) or 1,440 if you round to minutes with **Transform → Time → Round**. The table's size drops substantially. Remove `WebSessions` again (or disable load) before saving unless you want it in Module 10.
3. **Count the paths.** In Model view, temporarily set the `Sales` → `Products` relationship to **Both** directions, re-run the Part D good query with Clear Cache, and compare SE queries and time. — *Answer:* results are unchanged, but the engine must consider the reverse path; on this small model the difference is small, which is the point: bidirectional filters cost little until the model is large, and by then they are everywhere. Set it back to **Single**.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Bad Online Revenue` returns blank | `Stores[Channel]` values are `Store`/`Online`, case-sensitive match failed or Stores not related | Check the relationship `Sales[StoreID]` → `Stores[StoreID]` exists and the text is exactly `"Online"` |
| `Bad Avg Order Value` reads $590.85 | You pasted the ALLEXCEPT variant from the warning comment | Use the `VALUES ( Sales[OrderID] )` version; $465.64 is correct |
| DAX Studio does not appear in External Tools | Not installed, or Desktop was open during install | Install DAX Studio, restart Power BI Desktop |
| VertiPaq Analyzer shows `LocalDateTable_…` tables | Auto date/time is still on | Options → Current file → Data Load → untick Auto date/time |
| Performance Analyzer times look identical before and after | Second run served from cache | Change something, then use **Refresh visuals** once; or Clear Cache in DAX Studio |
| After removing `OrderLineID`, Module 8 visuals show errors | The DAX `Was Returned` column's LOOKUPVALUE referenced `Sales[OrderLineID]` | Delete the DAX column and use the Power Query `Was Returned` column from Option 2, or restore the column (Option 1) |
| Apply all slicers button not in the Buttons gallery | Older Desktop release | Insert a Blank button → Format → Action → Type: Apply all slicers; or update Desktop |

## Answer key

All formulas used in this lab, in order:

```dax
-- Part A (slow, correct): see snippets/bad_measures.dax
Bad Online Revenue =
SUMX ( FILTER ( Sales, RELATED ( Stores[Channel] ) = "Online" ), Sales[LineTotal] )

Bad Avg Order Value =
AVERAGEX (
    VALUES ( Sales[OrderID] ),
    VAR CurrentOrder = Sales[OrderID]
    RETURN SUMX ( FILTER ( Sales, Sales[OrderID] = CurrentOrder ), Sales[LineTotal] )
)

Bad Customer Count =
COUNTROWS ( SUMMARIZE ( Sales, Sales[CustomerID] ) )

Bad Margin % =
IF ( SUM ( Sales[LineTotal] ) = 0, 0,
    ( SUM ( Sales[LineTotal] ) - SUM ( Sales[LineCost] ) ) / SUM ( Sales[LineTotal] ) )

Bad Top Product Revenue =
MAXX ( Products,
    SUMX ( FILTER ( Sales, Sales[ProductID] = Products[ProductID] ), Sales[LineTotal] ) )

Bad Discounted Revenue =
SUMX ( Sales, IF ( Sales[Discount] > 0, Sales[LineTotal], 0 ) )

-- Part C (fast, identical results): see snippets/good_measures.dax
-- Online Revenue, Average Order Value (X), Customer Count and Margin % already exist (Level 1, Modules 04-05)
Online Revenue = CALCULATE ( [Total Revenue], Stores[Channel] = "Online" )
Average Order Value (X) = AVERAGEX ( VALUES ( Sales[OrderID] ), [Total Revenue] )
Customer Count = DISTINCTCOUNT ( Sales[CustomerID] )
Margin % = DIVIDE ( [Gross Margin], [Total Revenue] )
Top Product Revenue = MAXX ( VALUES ( Products[ProductID] ), [Total Revenue] )
Discounted Revenue = CALCULATE ( [Total Revenue], Sales[Discount] > 0 )

-- Part D
Top Product Revenue (TOPN) =
SUMX ( TOPN ( 1, VALUES ( Products[ProductID] ), [Total Revenue], DESC ), [Total Revenue] )

-- Stretch
Revenue (Agg) = SUM ( Sales_Agg[Revenue] )
```

Power Query (stretch): `snippets/sales_agg.m`.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Cards: $21,886,208.83 · $465.64 · 22,726 · 46.02% · $803,626.14 · $25,574,280.16; table and matrix slowest |
| B1 | Largest columns: OrderLineID (169,502), OrderID (108,695), Customers[Email] (23,999), CustomerID (24,000 / 22,726), Customers[City] (15,185); LineTotal only 1,997 distinct |
| B | .pbix smaller; LineTotal is Fixed decimal; BirthDate removed, Email kept for Module 10; Auto date/time off; Total Revenue $50,613,219.96 |
| C | Good measures equal Bad measures; biggest ms drop on Top Product Revenue and Discounted Revenue; wrong variant of AOV = $590.85 |
| D | Online row = 803,626.14; Bad version: many SE queries, Records in the hundreds of thousands; CallbackDataID only in Bad Discounted Revenue |
| E | 7 visuals + 1 button; Online Revenue with Region = Online, Year = 2025 = $5,393,310.76 |
| Stretch 1 | Sales_Agg = 15,269 rows; Revenue (Agg) grand total $50,613,219.96 |
