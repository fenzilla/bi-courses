# Lab 10: Formatting and visual best practices

**Course:** Tableau · Level 1 · Module 10
**Time:** 80–90 minutes (Parts A–G ≈ 55 min, Part H ≈ 30 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "The Sales Overview works, but Dana is going to see it next week. Make it look like it came from a professional team, make the numbers readable, and tell me what is wrong with the dashboard Finance sent me."
**You will build:** a Meridian workbook theme (fonts, line defaults, a custom color palette), readable number formats, a store trend inside the map tooltip, reference lines, an annotation, dynamic titles, and a clean rebuild of a deliberately bad dashboard.
**Start from:** `Meridian-L1-M09.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M10.twbx`

## Before you start

- Files needed: `Meridian-L1-M09.twbx`; `shared-data/data/L1-core/sales_all.csv` (for the Python check in Part F); the snippets in `snippets/` (`Preferences.tps`, `calculations.txt`, `peak_month_2025.py`).
- Concepts from the lecture this lab exercises, in order: the formatting hierarchy and Format → Workbook (slides "Three levels, most specific wins", "The Format pane tabs", "Scopes inside the Format pane", "Demo: setting the Meridian workbook defaults"); custom number formats ("Custom number format codes", "Built-in number and date formats"); color types and `Preferences.tps` ("Three kinds of color encoding", "A custom palette: Preferences.tps", "Assigning and refining color"); Viz in Tooltip ("Editing tooltips and Viz in Tooltip"); reference lines ("The Analytics pane", "Where a reference line gets its value", "Demo: average line and store trend in a tooltip"); annotations ("Annotations: three kinds"); dynamic titles and the dashboard-title workaround ("Dynamic titles and captions"); design principles and anti-patterns ("Design principles that hold up", "Anti-patterns you will see this year", "Before and after: Marcus's Sales Overview"); accessibility ("Accessibility").
- Sheet and field names below are the ones Lab 9 used: sheets **Revenue Trend** (monthly line), **Revenue by Category** (bar), **Store Map** (symbol map), four KPI text sheets (**KPI Revenue**, **KPI Margin %**, **KPI Orders**, **KPI AOV**) and the dashboards **Sales Overview** and **Products**; fields carry the Lab 2 spaced names **Order Date**, **Store Name**, **Line Total**, **Line Cost** (Region and Category were never renamed). If you rejoin, use the same names; the tooltip filter in Part D depends on **Store Name** being spelled exactly so.
- Tableau Public users: everything in this lab works in Tableau Public (Desktop). `Preferences.tps` goes in the same `My Tableau Repository` folder. Save to your profile as "Meridian L1 M10" and hide it from your gallery.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`. On the Data Source page drag `products.csv` and `stores.csv` onto the canvas and relate them on **ProductID** and **StoreID** (Lab 2).
2. Rename the data source **Meridian Sales** and rename the fields as in the Module 2 rename table: `LineTotal` → **Line Total**, `LineCost` → **Line Cost**, `OrderDate` → **Order Date**, `OrderID` → **Order ID**, `StoreName` → **Store Name**, `StoreID` → **Store ID**.
3. Create the Module 5 and 7 calculated fields: `Gross Margin` = `SUM([Line Total]) - SUM([Line Cost])`, `Margin %` = `[Gross Margin] / SUM([Line Total])` and `Average Order Value` = `SUM([Line Total]) / COUNTD([Order ID])`.
4. Create a parameter **Select Measure** (String, list: Revenue, Units, Gross Margin) and a calculated field `Selected Measure` = `CASE [Select Measure] WHEN "Revenue" THEN SUM([Line Total]) WHEN "Units" THEN SUM([Quantity]) ELSE [Gross Margin] END` (Lab 6).
5. Build the sheets: **Revenue Trend** (continuous `MONTH(Order Date)` on Columns, `SUM(Line Total)` on Rows, line), **Revenue by Category** (`Category` on Rows, `SUM(Line Total)` on Columns, sorted descending), **Store Map** (`Latitude` and `Longitude` from the Stores table with their geographic roles, `Longitude` on Columns, `Latitude` on Rows, `Store Name` on Detail, `SUM(Line Total)` on Size, `Channel` = Store on Filters), **KPI Revenue** (`SUM(Line Total)` on Text), **KPI Margin %** (`Margin %` on Text), **KPI Orders** (`COUNTD(Order ID)` on Text) and **KPI AOV** (`Average Order Value` on Text).
6. Create a dashboard **Sales Overview**, fixed size 1200 × 800, with the KPI tiles across the top, the trend beneath, the category bar bottom-left and the map bottom-right. Add a `Region` filter card and apply it to all worksheets using this data source.

You can now start Part A.

---

## Part A: Workbook defaults (≈8 min)

Set the defaults once so every sheet, and every sheet you build later, agrees.

1. Open `Meridian-L1-M09.twbx`. Go to any worksheet (not a dashboard) and choose **Format → Workbook…**. The Format Workbook pane replaces the Data pane on the left.
2. Under **Fonts**, click **All** and set the font to **Tableau Book**, size **10**. Every text element on every sheet changes.
3. Click **Worksheet Titles** and set **Tableau Semibold**, size **12**. Click **Dashboard Titles** and set **Tableau Semibold**, size **16**.
4. Click **Tooltips** and confirm **Tableau Book 10** (it inherits from All; leave it).
5. Under **Lines**, set **Gridlines** to **Off**. Set **Zero Lines** to a light grey solid line (choose the second-lightest grey in the color picker, solid, thinnest width). Leave **Reference Lines** at the default for now.
6. Click through **Revenue Trend**, **Revenue by Category** and **Store Map**. Each one now has no gridlines and 10-point text.
7. On **Revenue Trend**, prove the hierarchy: choose **Format → Font**, and under **Sheet → Title** set size **14**. Only this sheet's title grows. Then click **Clear** at the bottom of the Format pane to remove the override again (we want all sheets consistent).

> 📷 _Screenshot: the Format Workbook pane with Fonts set to Tableau Book 10 and Gridlines Off, and three sheet tabs showing matching text sizes._

> ✅ **Checkpoint A:** Open **KPI Revenue**. The number still reads the unformatted grand total **50,613,219.96** (we fix the format in Part C), in 10-point Tableau Book, and the sheet has no gridlines. If a sheet still shows 9-point text, it carries a worksheet-level override: open **Format → Font** on that sheet and click **Clear**.

## Part B: The Meridian palette (≈10 min)

Tableau reads custom palettes from a small XML file named `Preferences.tps`.

1. Close Tableau (it reads the file only on start-up). Save your workbook first.
2. In a text editor, create a new file and paste the contents below (also in `snippets/Preferences.tps`):

```xml
<?xml version='1.0'?>
<workbook>
  <preferences>
    <color-palette name="Meridian" type="regular">
      <color>#2C5F2D</color>
      <color>#97BC62</color>
      <color>#50808E</color>
      <color>#E8893E</color>
      <color>#D9C7A3</color>
      <color>#6D2E46</color>
      <color>#028090</color>
      <color>#36454F</color>
    </color-palette>
  </preferences>
</workbook>
```

   The eight colors are Meridian's brand set: forest `2C5F2D`, moss `97BC62`, slate `50808E`, amber `E8893E`, sand `D9C7A3`, berry `6D2E46`, teal `028090`, charcoal `36454F`. `type="regular"` makes it a categorical palette.
3. Save the file as `Preferences.tps` (not `.tps.txt`; in Notepad choose *All files* as the type) in your **My Tableau Repository** folder. On Windows this is `C:\Users\<you>\Documents\My Tableau Repository`; on macOS it is `~/Documents/My Tableau Repository`. If a `Preferences.tps` already exists there, add the `<color-palette>` block inside its `<preferences>` element instead of replacing the file.
4. Optional check before restarting: from the repo root run `python3 -c "import xml.dom.minidom as m; m.parse('tableau/level-1/module-10-formatting-best-practices/snippets/Preferences.tps')"`. No output means the XML is valid. One stray character makes Tableau ignore the whole file silently.
5. Reopen Tableau and your workbook. Go to **Revenue by Category**. If `Category` is not already on **Color**, drag it there.
6. Click the **Color** card → **Edit Colors…**. In the **Select Color Palette** dropdown choose **Meridian** and click **Assign Palette**, then **OK**. The seven categories take the first seven colors in order of the legend sort.
7. Make the assignment follow the field: in the Data pane, right-click **Category** → **Default Properties → Color…**. The same dialog opens; choose **Meridian**, **Assign Palette**, **OK**. Now every current and future sheet that colors by Category uses the same hues.
8. Open **Store Map**. Drag **Region** (Stores table) to **Color** if it is not already there. Right-click **Region** in the Data pane → **Default Properties → Color…** → **Meridian** → **Assign Palette**. Five regions use the first five colors. On the Color card set **Opacity** to **75%** and **Border** to a thin white line so overlapping stores stay distinguishable.

> 📷 _Screenshot: Edit Colors dialog with "Meridian" selected and the seven categories mapped to forest, moss, slate, amber, sand, berry, teal._

> ✅ **Checkpoint B:** On **Revenue by Category** the longest bar, **Water Sports** (**$19,838,886.94**, 39.20% of revenue), is the first palette color, forest green `#2C5F2D`, and the same green appears for Water Sports on any other sheet you color by Category (check the **Products** dashboard). If **Meridian** is missing from the palette list, the file is in the wrong folder, has the wrong extension or has an XML error.

## Part C: Number formats (≈8 min)

1. In the Data pane right-click **Line Total** → **Default Properties → Number Format…**. Choose **Custom** and type:

```text
$0.0,,"M"
```

   Click **OK**. **KPI Revenue** now reads **$50.6M** and the axis of **Revenue by Category** shows $5.0M, $10.0M, $15.0M, $20.0M.
2. Right-click **Margin %** → **Default Properties → Number Format…** → **Custom**:

```text
0.0%
```

   **KPI Margin %** reads **46.0%**.
3. On **Revenue Trend**, right-click the vertical axis → **Edit Axis…**. Under **Axis Titles**, set **Title** to `Revenue ($M)` and untick the automatic subtitle. Click **OK**. The axis inherits the `$0.0,,"M"` format from the field, so the ticks read $0.5M, $1.0M, $1.5M.
4. For the **KPI Orders** tile, right-click **COUNTD(Order ID)** on Text → **Format…** → **Numbers → Number (Custom)**, 0 decimals, display units **None**. It reads **108,695**. (A format set via the pill applies to this sheet only; that is fine for a count that is used nowhere else.)
5. Optional: on **Store Map**, add a second copy of `SUM(Line Total)` to **Tooltip** and give that pill the custom format below so WEB shows $21.9M and a physical store shows $823.5K:

```text
[>=1000000]$0.0,,"M";$0.0,"K"
```

   This conditional syntax is widely used but not prominently documented; if your version ignores the bracket, use `$#,##0,"K"` instead.

> ✅ **Checkpoint C:** **KPI Revenue** reads **$50.6M**, **KPI Margin %** reads **46.0%**, and the **Revenue Trend** axis title reads *Revenue ($M)* with ticks in $M. Method: $50,613,219.96 ÷ 1,000,000 = 50.6; Margin % = ($50,613,219.96 − $27,320,441.90) ÷ $50,613,219.96 = 46.02% → 46.0%.

## Part D: Viz in Tooltip on the Store Map (≈10 min)

Marcus wants to hover a store and see its monthly trend without leaving the map.

1. Right-click the **Revenue Trend** tab → **Duplicate**. Rename the copy **Store Monthly Trend**.
2. On **Store Monthly Trend**, if **Category** or any other field is on Color, remove it; keep a single line of `SUM(Line Total)` by continuous `MONTH(Order Date)`. Right-click the title → **Hide Title**. Right-click the vertical axis → **Edit Axis…**, clear the title text and click **OK**. Hide the month axis title the same way.
3. Make it small: in the toolbar fit dropdown choose **Entire View**. The tooltip will size it by the `maxwidth`/`maxheight` attributes.
4. Go to **Store Map**. On the Marks card click **Tooltip**. Place the cursor on a new line under the existing text and choose **Insert → Sheets → Store Monthly Trend**. Tableau inserts a tag like:

```text
<Sheet name="Store Monthly Trend" maxwidth="300" maxheight="300" filter="<All Fields>">
```

5. Edit the tag so it reads exactly:

```text
<Sheet name="Store Monthly Trend" maxwidth="400" maxheight="300" filter="<Store Name>">
```

   `filter="<Store Name>"` tells Tableau to filter the inserted sheet to the store you hover and nothing else. Untick **Include command buttons** so the hover is a clean card. Click **OK**.
6. Hover **Meridian Grand Rapids** (Michigan, Central region). A 400-pixel-wide monthly line appears inside the tooltip. Notice the **Store Monthly Trend** tab now shows a small tooltip icon and the sheet is hidden from dashboards.

> 📷 _Screenshot: the Store Map with a tooltip open over Grand Rapids showing the store name, $823.5K and a small monthly line chart._

> ✅ **Checkpoint D:** Hovering **Meridian Grand Rapids** shows revenue **$823,480.17** (or **$823.5K** if you did step C5) and a line chart whose peaks are in the summer months. Hovering **meridianoutfitters.com** (WEB) shows **$21,886,208.83** and a line roughly twenty times taller. If the inserted chart shows the same line for every store, the filter is still `<All Fields>` and Store Name is not on the map's Marks card: put **Store Name** on **Detail**.

## Part E: Reference lines (≈8 min)

1. Open **Revenue by Category**. Click the **Analytics** tab (next to **Data**). Drag **Reference Line** onto the view and drop it on **Table** in the pop-up.
2. In the dialog: **Scope** Entire Table; **Value** `SUM(Line Total)`, aggregation **Average**; **Label** Value; **Tooltip** Automatic; **Line** a dashed grey. Click **OK**.
3. Right-click the new line → **Format…**. Under **Reference Line Label → Numbers** choose **Custom** and type `$#,##0` so the label reads a whole-dollar figure rather than $7.2M.
4. Now a target line on the trend. Open **Revenue Trend**. In the Data pane click the ▾ at the top right → **Create Parameter…**. Name **Monthly Target**, data type **Float**, current value **1200000**, display format Currency with 0 decimals, **Allowable values** Range, minimum **500000**, maximum **2000000**, step **50000**. Click **OK**.
5. Right-click **Monthly Target** in the Data pane → **Show Parameter**.
6. From the **Analytics** tab drag **Reference Line** onto the trend and drop on **Table**. **Value** → choose **Monthly Target** from the parameter section of the dropdown. **Label** Custom: `Target <Value>`. Line solid amber (`#E8893E` from the Meridian palette). Click **OK**.
7. Move the parameter slider to **1,500,000**. The line moves; only four months clear it: July 2025 ($1.59M), December 2025 ($1.53M), June 2026 ($1.58M) and July 2026 ($1.67M).

> ✅ **Checkpoint E:** The average line on **Revenue by Category** is labelled **$7,230,460**. Method: total revenue ÷ 7 categories = $50,613,219.96 ÷ 7 = $7,230,459.99 (the dollars-only format rounds up). Only **Water Sports** ($19.8M) and **Camping** ($7.5M) are above the line. The target line on **Revenue Trend** sits at $1.2M and moves when you change **Monthly Target**.

## Part F: Annotate the peak month (≈8 min)

Find the peak month of 2025 yourself before trusting the chart.

1. From the repo root run the script in `snippets/peak_month_2025.py` (or the one-liner below). Method: filter `sales_all.csv` to OrderDate in 2025, sum **LineTotal** by calendar month (the first seven characters of the ISO date), take the maximum.

```python
import csv
from collections import defaultdict
rev = defaultdict(float)
for row in csv.DictReader(open("shared-data/data/L1-core/sales_all.csv")):
    if row["OrderDate"].startswith("2025"):
        rev[row["OrderDate"][:7]] += float(row["LineTotal"])
peak = max(rev, key=rev.get)
print(peak, round(rev[peak], 2))   # 2025-07 1590105.83
```

2. The result is **2025-07, $1,590,105.83**: July 2025 is the peak month of 2025. (July 2026 at $1,667,118.48 is higher still, which is why the annotation names the year.) Cross-check against the monthly table in `REFERENCE_NUMBERS.md` (July 2025 = 1,590,105.83).
3. On **Revenue Trend**, hover the July 2025 mark to confirm the tooltip shows $1.6M (format from Part C). Right-click that mark → **Annotate → Mark**.
4. In the Edit Annotation box delete the default text and type `Peak month: ` then **Insert → MONTH(Order Date)**, a space, and **Insert → SUM(Line Total)**. Click **OK**. The annotation reads **Peak month: July 2025 $1.6M (the year in the label matters: July 2026 is higher)** and will update if the data is refreshed.
5. Right-click the annotation → **Format…** and give it a white box with a thin grey border so it reads over the line. Drag it up and to the left so it does not cover the December peak.
6. Optional: right-click an empty spot over June–August → **Annotate → Area**, drag a box over the three summer months and type `Summer season`.

> ✅ **Checkpoint F:** The annotation on **Revenue Trend** points at **July 2025** and shows **$1.6M**; your script printed **2025-07 1590105.83**. If the annotation shows a different month, you right-clicked a neighbouring mark: delete it and zoom in before right-clicking.

## Part G: Dynamic titles (≈8 min)

1. On **Revenue by Category**, make sure the measure on Columns is `Selected Measure` (the CASE calculation from Lab 6 driven by the **Select Measure** parameter). If you rebuilt from scratch, swap `SUM(Line Total)` for `Selected Measure` now.
2. Double-click the sheet title. Delete the text, choose **Insert → Parameters.Select Measure**, then type ` by Category` after the inserted tag. The title source reads:

```text
<Parameters.Select Measure> by Category
```

   Click **OK**. Show the parameter (right-click **Select Measure** → **Show Parameter**) and switch it to **Units**: the title changes to *Units by Category*.
3. Now the dashboard title. Open **Sales Overview**, double-click its title and look at the **Insert** menu: it offers parameters and the sheet name, but not the **Region** filter. A filter is a set of allowed values, not a single value, so a dashboard title cannot display it. We give it a worksheet whose only job is to be a title.
4. Create a calculated field **Region Title**:

```text
IF MIN([Region]) = MAX([Region]) THEN MIN([Region]) ELSE "All Regions" END
```

   When the Region filter leaves one region, MIN and MAX agree and the calculation returns its name; otherwise it returns "All Regions". (`ATTR([Region])` does the same but shows `*` for mixed values.)
5. New worksheet, name it **Region Title**. Drag **Region Title** onto **Detail** (it is an aggregate, so it does not change the level of detail of an empty view). Double-click the title and set it to:

```text
Sales Overview: <AGG(Region Title)>
```

   Choose the dashboard-title font size (16, Tableau Semibold). Right-click the empty view → **Format…** and set the worksheet shading to none; hide any headers so only the title shows. Set the fit to **Entire View**.
6. On **Sales Overview**, remove the built-in dashboard title (**Dashboard → Show Title** untick) and drop the **Region Title** sheet into the top of the dashboard, height about 50 px.
7. Click the **Region** filter card's ▾ → **Apply to Worksheets → All Using This Data Source** (it should already be set from Lab 9; this confirms **Region Title** is included).
8. Add a **Text** object at the bottom of the dashboard with the caption `Data: Meridian sales 2022-01 to 2026-10. Revenue = sum of line totals after discount.` in 9-point grey. Finally add a caption to the trend sheet: on **Revenue Trend**, **Worksheet → Show Caption**, and set it to `Data through <Data Update Time>`.

> ✅ **Checkpoint G:** With the Region filter set to **West** only, the top of **Sales Overview** reads **Sales Overview: West** and the KPI tile reads **$9.2M** (West revenue = $9,223,765.26). With all regions ticked it reads **Sales Overview: All Regions** and **$50.6M**. Switching **Select Measure** to **Units** retitles the bar chart *Units by Category*.

## Part H: The critique (≈30 min)

Lena's team sent Marcus a dashboard called **Finance Sales View**. You cannot open it, but here is an exact description. Read it, list at least six problems, then rebuild it properly.

> **Finance Sales View**, size **Automatic**. Nine sheets tiled in a 3 × 3 grid with no padding. Top-left: a pie chart of revenue by **Subcategory** (35 slices, Tableau 20 palette repeated, legend of 35 entries down the right edge). Top-middle: a bar chart of revenue by Category, each bar a different color from Tableau 20, with no axis title and raw values like 19838886.94 on the labels. Top-right: a dual-axis chart with revenue bars (left axis, $0 to $12M) and a Margin % line (right axis, 45.9% to 46.1%, **not synchronized**), titled "Sheet 7"; the margin line appears to climb steeply with revenue. Middle row: a 3D-effect bar chart exported from Excel and added as an image; a text table of 40 stores in 8-point font; a map colored red for stores below $700K and green above, with no legend. Bottom row: a line of monthly revenue starting its axis at $300,000; a scatter of units vs margin with default titles "Sheet 8"; a KPI tile reading 0.4602 above the word "AGG(Margin %)". No dashboard title. Every sheet title is a default like "Sheet 5" or "Sheet 8".

1. In a text object on a new dashboard called **Critique**, or in your notes, list **at least six** specific problems. For each, name the anti-pattern (from the lecture) and the fix. Compare with the model answer in the answer key when done.
2. Rebuild it as a clean four-view dashboard named **Finance Sales View (clean)**:
   - **Dashboard → Size** fixed **1200 × 800**.
   - Top: a horizontal container with **KPI Revenue** ($50.6M), **KPI Margin %** (46.0%) and **KPI Orders** (108,695), each with the Measure Names header hidden (right-click header → untick **Show Header**) and a one-word title.
   - Middle, full width: **Revenue Trend** with the target line and the July 2025 annotation, title `Revenue up 12.9% in 2025; summer peaks each year, July 2025 at $1.6M`.
   - Bottom-left: **Revenue by Category** with the average line, Meridian palette, title from Part G.
   - Bottom-right: a new sheet **Margin % by Category**: `Category` on Rows, `Margin %` on Columns, bars in one color (charcoal `#36454F`), axis fixed from **0** to **60%** (right-click axis → **Edit Axis** → Fixed), sorted by Margin % descending, title `Margin % by Category (company 46.0%)` with a constant reference line at the company margin: drag **Reference Line**, Value **Constant** `0.4602`, label Custom `Company 46.0%`.
   - Replace the red/green map idea: color stores by **Region** (Meridian palette) and let the **size** of the mark carry revenue; if a status is needed, add the **Above Target** calculation `SUM([Line Total]) >= [Monthly Target]` to **Shape** (tick/cross) as well as color.
   - Outer padding 8 px on every object (Layout tab), consistent inner padding 4 px, no borders.
   - Add alt text to each sheet object: object ▾ menu → **Accessibility → Edit Alt Text** (Tableau 2023.1 or later; if your version lacks it, write the description in a hidden text object instead).
3. Compare the two dashboards side by side and write one sentence in the **Critique** text object that states the single most important fix.

> 📷 _Screenshot: the clean Finance Sales View: three KPI tiles, a full-width trend with an amber target line and the July annotation, the category bar with its average line, and a charcoal Margin % bar with the 46.0% company line._

> ✅ **Checkpoint H:** Your rebuilt dashboard has exactly **4 views plus the KPI row**, a fixed size of **1200 × 800**, no sheet named "Sheet N", every number formatted ($50.6M, 46.0%, 108,695), the **Margin % by Category** axis fixed 0–60% with a line at **46.0%**, and your critique lists **≥ 6** problems that match the anti-pattern list.

## Wrap-up

- Save as `Meridian-L1-M10.twbx` (**File → Save As**, type *Tableau Packaged Workbook*). Tableau Public: save to your profile as "Meridian L1 M10" and hide it.
- What you built: a workbook with consistent fonts, a Meridian brand palette that follows **Category** and **Region** onto every sheet, readable number formats, a map whose tooltip shows each store's monthly trend, an average line and a parameter-driven target line, an annotated record month, titles that respond to parameters and to the Region filter, and a clean rebuild of a bad dashboard with a written critique.
- What's next: Module 11 opens `Meridian-L1-M10.twbx`, turns Sales Overview and the clean Finance view into a five-point story about Meridian's growth, and publishes the workbook.

## Stretch goals

1. **Diverging color done right.** On a new sheet, put `YEAR(Order Date)` on Columns, `Category` on Rows and a quick table calculation **Percent Difference** (Compute Using Table (across)) of `SUM(Line Total)` on Color with the **Orange-Blue Diverging** palette; in **Edit Colors → Advanced** set **Center** to **0**. — *Answer:* every 2023–2025 cell is blue (positive growth); the 2026 column is orange because 2026 is Jan–Oct only (−8.96% overall). The center must be set explicitly, otherwise Tableau centers on the data's midpoint and positive growth looks negative.
2. **Bullet graph with a distribution band.** On **Revenue by Category** add a **Distribution Band** from the Analytics pane, **Computation** Percentages 60, 80 of **Average** of `SUM(Line Total)`. — *Answer:* bands at 60% and 80% of $7,230,459.99, i.e. **$4,338,276** and **$5,784,368**; Climbing ($5.57M), Apparel ($5.17M), Hiking and Footwear ($4.87M) fall between the bands; Accessories ($2.81M) is below both.
3. **Logarithmic axis.** Duplicate **Store Map** as a bar chart of revenue by **Store Name** sorted descending, then set the axis **Scale** to **Logarithmic**. — *Answer:* WEB ($21.9M) no longer dwarfs the 39 physical stores (between $242,526.19 for Portland and $823,480.17 for Grand Rapids), and the differences among stores become visible; add "log scale" to the axis title because readers assume linear.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| **Meridian** is not in the palette list | File saved as `Preferences.tps.txt`, in the wrong folder, or Tableau was not restarted; or an XML error | Check the extension and folder (`My Tableau Repository`), validate with the Python one-liner, restart Tableau |
| KPI shows `$50.6M` on one sheet but `50,613,219.96` on another | Format was set on the pill (sheet level) rather than on the field | Right-click **Line Total** in the Data pane → **Default Properties → Number Format** |
| Tooltip chart shows the same line for every store | Filter attribute is `<All Fields>` and **Store Name** is not on the map's Marks card | Edit the tag to `filter="<Store Name>"` and put **Store Name** on **Detail** |
| Average line reads **$7.2M** instead of $7,230,460 | Label inherits the field's `$0.0,,"M"` format | Right-click the line → **Format…** → Reference Line Label → Numbers → Custom `$#,##0` |
| Region Title shows `*` or stays "All Regions" with one region selected | You used `ATTR` (shows `*` when mixed) or the Region filter is not applied to the Region Title sheet | Use the MIN = MAX calculation; set the filter to **Apply to Worksheets → All Using This Data Source** |
| Annotation disappears when you filter to another region | Mark annotations belong to a mark; when the mark is filtered out, the annotation hides | Expected behaviour; use a **Point** annotation if it must always show |
| Parameter line does not move | Reference line value is a **Constant**, not the parameter | Right-click the line → **Edit** → Value → **Monthly Target** |

## Answer key

All formulas, format codes and tags used in this lab, in order:

```text
-- Part B: snippets/Preferences.tps (categorical palette "Meridian")
<?xml version='1.0'?>
<workbook>
  <preferences>
    <color-palette name="Meridian" type="regular">
      <color>#2C5F2D</color> <color>#97BC62</color> <color>#50808E</color>
      <color>#E8893E</color> <color>#D9C7A3</color> <color>#6D2E46</color>
      <color>#028090</color> <color>#36454F</color>
    </color-palette>
  </preferences>
</workbook>

-- Part C: number formats
Line Total (Default Properties)      $0.0,,"M"
Margin % (Default Properties)        0.0%
Store tooltip (optional)             [>=1000000]$0.0,,"M";$0.0,"K"
Reference line label                 $#,##0

-- Part D: tooltip tag
<Sheet name="Store Monthly Trend" maxwidth="400" maxheight="300" filter="<Store Name>">

-- Part E: parameter
Monthly Target: Float, current 1200000, range 500000–2000000 step 50000

-- Part F: annotation text
Peak month: <MONTH(Order Date)> <SUM(Line Total)>

-- Part G
Sheet title:   <Parameters.Select Measure> by Category
Region Title = IF MIN([Region]) = MAX([Region]) THEN MIN([Region]) ELSE "All Regions" END
Title sheet:   Sales Overview: <AGG(Region Title)>
Caption:       Data through <Data Update Time>

-- Part H
Above Target = SUM([Line Total]) >= [Monthly Target]
Margin % by Category: axis Fixed 0–0.6; constant reference line 0.4602 labelled "Company 46.0%"
```

```python
# Part F method (snippets/peak_month_2025.py)
import csv
from collections import defaultdict
rev = defaultdict(float)
for row in csv.DictReader(open("shared-data/data/L1-core/sales_all.csv")):
    if row["OrderDate"].startswith("2025"):
        rev[row["OrderDate"][:7]] += float(row["LineTotal"])
peak = max(rev, key=rev.get)       # '2025-07', 1590105.83
```

**Part H model critique** (any six of these earn full marks; the fix is in brackets):

1. **Pie of 35** subcategories with a 35-entry legend. Unreadable slivers. [Sorted bar of top subcategories, or Category bar with drill-down.]
2. **Rainbow categories**: every category bar a different Tableau 20 color while the label already names it. [One color, or the Meridian palette consistently and only when color is reused elsewhere.]
3. **Unsynchronized dual axis**: Margin % on a 45.9–46.1% axis next to revenue bars makes a 0.2-point wobble look like margin tracks revenue. [Synchronize if units match; here they don't, so two separate charts: revenue trend and Margin % by Category on a 0–60% axis.]
4. **Truncated axis** on the monthly revenue line starting at $300,000. [Include zero, or state in the title that the chart shows change.]
5. **3D chart pasted as an image**: bar tops cannot be read against the axis and the image does not filter. [Rebuild as a native 2D bar.]
6. **Tiny fonts**: a 40-row store table in 8-point text. [Move stores to their own dashboard or a Top N; body text 10 pt minimum.]
7. **Red/green only** map with no legend. [Meridian palette by Region with size for revenue; if status is needed, add a shape as a redundant cue and a legend.]
8. **No number formats / no units**: 19838886.94, 0.4602, "AGG(Margin %)". [$19.8M, 46.0%, header hidden, tile titled Margin %.]
9. **Default titles** "Sheet 5", "Sheet 7", no dashboard title. [Insight titles: "Revenue up 12.9% in 2025…".]
10. **Automatic size** and nine views with no padding: the Z-pattern is lost and the layout reflows on every screen. [Fixed 1200 × 800, four views, 8 px padding.]
11. **Accessibility**: 8-pt text, red/green, no alt text. [Contrast, 10–12 pt, alt text on each object.]

The single most important fix: **answer one question with four views at a fixed size**; most of the other problems disappear when the nine sheets become four.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | KPI Revenue shows 50,613,219.96 in Tableau Book 10, no gridlines |
| B | Water Sports = $19,838,886.94 (39.20%), colored `#2C5F2D` on every sheet |
| C | $50.6M; 46.0%; trend axis titled Revenue ($M) |
| D | Grand Rapids tooltip $823,480.17 ($823.5K) with monthly line; WEB $21,886,208.83 |
| E | Average line $7,230,460 (= $50,613,219.96 ÷ 7 = $7,230,459.99); target line at $1.2M, movable |
| F | Peak month July 2025 = $1,590,105.83 (shown as $1.6M) |
| G | "Sales Overview: West" with $9.2M (West = $9,223,765.26); "All Regions" with $50.6M |
| H | 4 views + KPI row, 1200 × 800, Margin % axis 0–60% with 46.0% line, ≥ 6 problems listed |
