# Lab 03: The Meridian design system

**Course:** Tableau · Level 3 · Module 03
**Time:** 90–95 minutes (Parts A–E ≈ 85 min; Part F ≈ 10 min and may be finished as homework). Part E is timed: the goal is under 30 minutes.
**Stakeholder request:** Dana Whitfield, CEO, asks: "Make every Meridian dashboard recognisably ours, make sure anyone can read them, and prove the next one takes an afternoon, not a week." Priya Natarajan, Head of E-commerce, supplies the proof case: "I need a Web Sessions Overview by Friday."
**You will build:** a palette family in `Preferences.tps`; a component library workbook `Meridian-Design-System.twbx` (KPI tile with ▲▼, header, four chart templates, a Tokens sheet, an 8-px grid); a **Meridian Template** dashboard (1400 × 900) with Overview / Products / Stores tabs via parameter actions and dynamic zone visibility, a collapsible filter pane, a role-based analyst zone and an empty-state zone; an accessibility pass with computed WCAG contrast ratios; a **Web Sessions Overview** built from the template by Replace Data Source; and `design-system.md`.
**Start from:** `Meridian-L3-M01.twbx` (the Module 1 workbook on the **Meridian Sales (Certified)** published source) or see *Rejoining* below. Module 2 produced flows and scripts, not a workbook.
**Save as:** `Meridian-L3-M03.twbx` (the design-system workbook; also kept as `Meridian-Design-System.twbx`), `Meridian-Web-Sessions.twbx`, `design-system.md`

## Before you start

- Files needed: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`, `dates.csv` (only if rejoining); `shared-data/data/L3-enterprise/web_sessions.csv` (Part E); this module's `snippets/`: `Preferences.tps`, `calculations.txt`, `contrast_check.py`, `swap_palette.py`, `design-system-template.md`.
- Python 3 on your machine for the XML check (Part A), the contrast script (Part D) and the stretch goal. No extra packages.
- Concepts from the lecture this lab exercises, in order: the four layers and tokens (slides "The four layers of a dashboard design system", "Color tokens", "Type scale and spacing grid", "Choosing the color family", demo); the component library (slide "The component library workbook"); dynamic zone visibility patterns and their calcs ("Dynamic zone visibility patterns", "Visibility calcs for the Meridian Template", "Layout container mastery", demo "the tab row"); Replace Data Source ("Applying a template to new data"); accessibility ("Accessibility compliance checklist", "Contrast ratios"); performance budgets; UX testing; the three templates.
- Tableau Desktop 2025.x (Creator). Dynamic zone visibility needs 2022.3+. `ISMEMBEROF` only returns true when you are signed in to Tableau Cloud/Server and belong to the group; Part C gives a Desktop fallback. Tableau Public works for everything except the group check and publishing to a locked project.
- Keyboard note: in Desktop, Show/Hide and Navigation buttons respond to **Alt + click** outside presentation mode (**F7**); parameter actions respond to a plain click.

### Rejoining if you don't have the previous file

You need a workbook on the Meridian sales model with `Margin %`. Minimum rebuild, about 8 minutes:

1. **Connect → Text file** → `sales_all.csv`. In the logical layer drag in `products.csv` (relate `ProductID`), `stores.csv` (`StoreID`) and `dates.csv` (`OrderDate` = `Date`). Tableau names fields with spaces (`Line Total`, `Order Date`, `Order ID`, `Store Name`). **Data → Extract**.
2. Calculated field **Margin %**: `(SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])`.
3. Sanity check on a blank sheet: `SUM(Line Total)` reads **$50,613,219.96**; `COUNTD(Order ID)` reads **108,695**.
4. Save as `Meridian-L3-M01.twbx` and continue. (If you have the Module 1 certified published source on your Cloud site, connect to that instead: **Connect → Tableau Server**.)

---

## Part A: The palette family in `Preferences.tps` (≈8 min)

Tokens first. Level 1 gave you one categorical palette; the design system needs three palette types in one file.

1. Open `snippets/Preferences.tps` in a text editor. It contains three `<color-palette>` elements inside `<workbook><preferences>`:
   ```xml
   <?xml version='1.0'?>
   <workbook>
     <preferences>
       <color-palette name="Meridian" type="regular">
         <color>#2C5F2D</color> <color>#97BC62</color> <color>#50808E</color> <color>#E8893E</color>
         <color>#D9C7A3</color> <color>#6D2E46</color> <color>#028090</color> <color>#36454F</color>
       </color-palette>
       <color-palette name="Meridian Green" type="ordered-sequential">
         <color>#EDF4E8</color> <color>#CDDBC9</color> <color>#ADC2AA</color> <color>#8CAA8A</color>
         <color>#6C916B</color> <color>#4C784C</color> <color>#1B3D1C</color>
       </color-palette>
       <color-palette name="Meridian Amber-Slate" type="ordered-diverging">
         <color>#B85C1C</color> <color>#E8893E</color> <color>#EEBD95</color> <color>#F4F1EC</color>
         <color>#A2B8BD</color> <color>#50808E</color> <color>#2F4F5A</color>
       </color-palette>
     </preferences>
   </workbook>
   ```
   `regular` is categorical (the eight Level 1 brand colors: forest, moss, slate, amber, sand, berry, teal, charcoal). `ordered-sequential` is one hue from light (low) to dark (high); step 6 is the brand forest green and step 7 a darker anchor so the ramp has range. `ordered-diverging` runs amber (below center) through a warm neutral `#F4F1EC` to slate (above center); it never uses red–green.
2. Validate the XML before Tableau sees it. From the repo root:
   ```bash
   python3 -c "import xml.dom.minidom as m; m.parse('tableau/level-3/module-03-dashboard-design-systems/snippets/Preferences.tps'); print('valid')"
   ```
   `valid` means well-formed. Any error message means Tableau would ignore the whole file silently.
3. Copy the file to your **My Tableau Repository** folder (`Documents\My Tableau Repository` on Windows, `~/Documents/My Tableau Repository` on macOS). If a `Preferences.tps` already exists there (it does if you did Level 1 Module 10), replace its `<color-palette name="Meridian">` block with all three blocks from this file; keep one `<preferences>` element.
4. Quit and restart Tableau Desktop. Preferences are read at startup only.
5. Open `Meridian-L3-M01.twbx`, **File → Save As** `Meridian-Design-System.twbx`. On any sheet with `Category` on Color click the Color card → **Edit Colors…** and open the **Select Color Palette** dropdown.

> 📷 _Screenshot: the Edit Colors dialog's palette dropdown listing Meridian, Meridian Green and Meridian Amber-Slate under the built-in palettes._

> ✅ **Checkpoint A:** The dropdown lists **Meridian**, **Meridian Green** and **Meridian Amber-Slate**. Choosing **Meridian Green** on a measure shows the **Stepped Color** and **Reversed** options (only ordered palettes have them). If any palette is missing, re-run step 2; if all three are missing, the file is in the wrong folder or has the wrong extension (`.tps.txt`).

## Part B: The component library workbook (≈20 min)

Every component is a worksheet with its title hidden, fit **Entire View**, and its format choices written down. Formulas are in `snippets/calculations.txt`.

### B1. Workbook tokens

6. **Format → Workbook**. Under **Fonts** set **All** to **Tableau Book 10** (the Body token). Under **Lines** set **Gridlines** to **Off** and **Zero Lines** to **Off**. Leave axis rulers on.
7. In the Data pane right-click `Category` → **Default Properties → Color…** → **Meridian** → **Assign Palette** → **OK**. Repeat for `Region`. Right-click `Line Total` → **Default Properties → Number Format…** → **Currency (Custom)**, 0 decimals (the table format token). Cards use a display-unit format later.
8. Create the parameters from `calculations.txt`: **Selected Year** (Integer, list 2022–2026, current **2025**), **Active Tab** (String, list `Overview`, `Products`, `Stores`, current **Overview**), **Show Filters** (Boolean, current **False**), **Preview Role** (String, list `Viewer`, `Analyst`, current **Viewer**). Right-click the Data pane → **Create Parameter…** for each.

### B2. KPI tile with ▲▼

9. **Analysis → Create Calculated Field**, one per line below (names before `=`). The tile compares the selected year with the one before it, so the same sheet serves any year.
   ```text
   Revenue Selected Year = SUM(IF YEAR([Order Date]) = [Selected Year] THEN [Line Total] END)
   Revenue Prior Year    = SUM(IF YEAR([Order Date]) = [Selected Year] - 1 THEN [Line Total] END)
   Revenue YoY %         = ([Revenue Selected Year] - [Revenue Prior Year]) / [Revenue Prior Year]
   KPI Arrow Revenue     = IF [Revenue YoY %] >= 0 THEN "▲" ELSE "▼" END
   KPI Direction Revenue = [Revenue YoY %] >= 0
   ```
   Build the Orders and Margin % versions the same way (`COUNTD([Order ID])` for orders; the margin tile shows the change in percentage points, `Margin Delta pts`, see the snippet).
10. New worksheet **KPI Revenue**. Mark type **Text**. Drag `Revenue Selected Year`, `KPI Arrow Revenue` and `Revenue YoY %` onto **Text**; drag `KPI Direction Revenue` onto **Color**. Click **Text → …** and lay out three lines: line 1 `Revenue` (Tableau Book 10, grey `#5F6B6E`); line 2 `<AGG(Revenue Selected Year)>` (Tableau Semibold **28**); line 3 `<AGG(KPI Arrow Revenue)> <AGG(Revenue YoY %)> vs prior year` (Tableau Book 10). Center-align. Right-click `Revenue Selected Year` on the Text shelf → **Format…** → Numbers **Currency (Custom)**, 1 decimal, Display Units **Millions**, suffix `M`. Format `Revenue YoY %` as Percentage, 1 decimal.
11. Edit Colors on `KPI Direction Revenue`: **True** = forest `#2C5F2D`, **False** = amber `#E8893E`. (Color is a redundant cue; the arrow and the sign carry the meaning for color-blind readers.)
12. Right-click the title → **Hide Title**. Fit **Entire View**. Right-click the sheet → **Format…** → Shading: worksheet **white**, no borders. Duplicate the sheet twice as **KPI Orders** and **KPI Margin %** and swap the fields.

> ✅ **Checkpoint B1:** With Selected Year = **2025**, KPI Revenue reads **$11.8M** (**$11,815,659.61** in the tooltip) with **▲ 12.9%** in forest; KPI Orders reads **25,485 ▲ 11.5%** (22,860 in 2024); KPI Margin % reads **46.1% ▲ 0.1 pts** (46.09 vs 46.01). Change Selected Year to **2026**: Revenue **$10.8M ▼ −9.0%** in amber (2026 is January–October only; −8.96%).

### B3. Header component

13. New worksheet **Header**. Create `Header Title = "Meridian Outfitters · Sales Overview · " + STR([Selected Year])` and `As Of Caption = "Source: Meridian Sales (Certified). Data through " + STR(MAX([Order Date])) + ". Design system v1.0"`. Mark type Text; `Header Title` on Text in **Tableau Semibold 20**, charcoal `#36454F`, left-aligned; `As Of Caption` on a second line in **Tableau Book 9**, grey `#5F6B6E`. Hide title, Entire View. This is the Display token and the Caption token in one sheet.

### B4. Chart templates

14. **Trend Monthly**: `Order Date` on Columns as continuous **Month** (right-click → Month, the green one), `SUM(Line Total)` on Rows. Mark type Line, color forest `#2C5F2D`, size one notch above thinnest. Right-click the axis → **Edit Axis** → title blank; **Format** → axis numbers `$#,##0.0,,"M"`. Hide title. Caption (**Worksheet → Show Caption**): `Monthly revenue, all channels.`
15. **Ranked Category**: `Category` on Rows, `SUM(Line Total)` on Columns, sort descending (toolbar sort or right-click pill → **Sort → Field**). Single color charcoal `#36454F` (one measure, no color encoding needed). Labels on (**Label → Show mark labels**), `$#,##0.0,,"M"`. Hide the axis (right-click → untick **Show Header**) since labels carry the value. Caption: `Revenue by category, ranked.`
16. **Category x Year**: `YEAR(Order Date)` on Columns, `Category` on Rows, `SUM(Line Total)` on Color **and** on Text. Mark type **Square** (a highlight table). Color card → **Edit Colors…** → **Meridian Green**, tick **Stepped Color**, 7 steps. Text format `$#,##0,"K"`. Caption: `Revenue by category and year; darker is higher.`
17. **Store Map**: double-click `Latitude` and `Longitude` (Stores), `Store Name` on Detail, `Region` on Color (Meridian palette follows from step 7), `SUM(Line Total)` on Size. Color card: **Opacity 75%**, **Border** white. Right-click the map → **Map Layers**, uncheck everything but **Base** and **Coastlines** (quiet background). Caption: `39 physical stores, sized by revenue, colored by region.`
18. Hide the title and set Entire View on every chart sheet. Right-click each sheet tab → **Color** → forest for the component sheets so they stand out in the tab strip.

### B5. The Tokens sheet and the 8-px grid

19. New worksheet **Tokens**. Documentation rows do not exist in the sales model, so give them a tiny source of their own: in a text editor create `tokens.csv` with three columns `Token,Value,Usage` and one row for every color (name, hex, usage), the four type sizes, the spacing values (unit 8, gutter 16, header 72, tab row 40, KPI row 120, canvas 1400 × 900) and the number formats (about 25 rows). **Data → New Data Source → Text file** → `tokens.csv`. On the new sheet put `Token`, `Value`, `Usage` on Rows, mark type Text, and hide the Abc column (right-click its header → **Hide**). Rename the sheet **Tokens**.
20. Swatches: duplicate the sheet as **Swatches**, keep only color rows (filter `Usage` contains `color`), mark type **Square**, `Value` (the hex) on Color → **Edit Colors…** and set each member to its own hex by double-clicking the swatch. Now the swatch shows the color next to its name. (This sheet is documentation; it uses its own small source and does not affect the sales model.)
21. **File → Save** (`Meridian-Design-System.twbx`). Also **Save As** `Meridian-L3-M03.twbx`; keep working in `Meridian-L3-M03.twbx` and copy back to the library name at the end.

> 📷 _Screenshot: the library workbook's sheet strip: KPI Revenue, KPI Orders, KPI Margin %, Header, Trend Monthly, Ranked Category, Category x Year, Store Map, Tokens, Swatches._

> ✅ **Checkpoint B2:** Ranked Category's first bar is **Water Sports $19.8M** (**$19,838,886.94**, 39.20%). Category x Year's darkest cell is **Water Sports × 2025 = $4,634,831.55** and its lightest is **Accessories × 2022 = $461,713.59**. Trend Monthly peaks at **July 2025 = $1,590,105.83**. Store Map shows **39** marks (WEB has no coordinates).

## Part C: The Meridian Template dashboard (≈22 min)

### C1. Frame and header

22. **Dashboard → New Dashboard**. Size → **Fixed**, **1400 × 900**. Rename **Meridian Template**. Untick **Dashboard → Show Title** (the Header sheet is the title).
23. Drag a **Vertical** container onto the empty canvas; it fills the page. In the **Layout** tab (left pane) select it and set **Outer Padding** 8 on all sides. In the **Item hierarchy** at the bottom of the Layout tab, double-click its name and rename it **Page**.
24. Into **Page** drop a **Horizontal** container; rename it **Header Row**. In the Layout tab type **72** into its height box, which fixes the height (Tableau drops the automatic sizing when you type a value; the container's arrow ▾ menu also shows **Fixed Height** ticked). Drop **Header** into it. Right-click the Header object → **Fit → Entire View** if not already.
25. Below Header Row drop another **Horizontal** container, rename **Tab Row**, fixed height **40**.
26. Below that a **Vertical** container, rename **Body**. Leave its height flexible; it absorbs the rest of the 900 px.

### C2. Tab row with parameter actions and dynamic zone visibility

27. Create the tab calcs:
    ```text
    Tab Label Overview = "Overview"
    Tab Label Products = "Products"
    Tab Label Stores   = "Stores"
    Is Active Overview = [Tab Label Overview] = [Active Tab]
    Show Overview = [Active Tab] = "Overview"
    Show Products = [Active Tab] = "Products"
    Show Stores   = [Active Tab] = "Stores"
    ```
    and `Is Active Products`, `Is Active Stores` likewise.
28. Worksheet **Tab Overview**: mark type **Text**, `Tab Label Overview` on **Text** (Tableau Semibold 12, centered), `Is Active Overview` on **Color**. Edit Colors: **True** = forest `#2C5F2D`, **False** = caption grey `#5F6B6E` (both pass 4.5:1 on white, see Part D). Right-click the sheet → **Format…** → Shading white; add a bottom border in forest for the active state only if your version supports per-mark borders, otherwise rely on the color and weight contrast. Hide title, Entire View. Duplicate as **Tab Products** and **Tab Stores**, swapping the two fields.
29. Drop the three tab sheets into **Tab Row**; select the container → arrow ▾ → **Distribute Contents Evenly**. Inner padding 0, outer padding 0 on the tab sheets so they touch; 8 between row and body comes from the Body's outer padding.
30. Into **Body**, drop three **Vertical** containers one above the other; rename **Overview Content**, **Products Content**, **Stores Content**. Set Body's outer padding to 8.
31. Fill **Overview Content**: a **Horizontal** container **KPI Row**, fixed height **120**, with **KPI Revenue**, **KPI Orders**, **KPI Margin %**, distributed evenly, outer padding 8 each; below it a **Horizontal** container with **Trend Monthly** (left, 60%) and **Ranked Category** (right).
32. Fill **Products Content**: **Category x Year** on top and a duplicate of **Ranked Category** filtered to the Selected Year below (duplicate the sheet, rename **Ranked Category (Year)**, add `YEAR(Order Date)` to Filters and tick **Show Parameter**... instead use a filter condition `YEAR([Order Date]) = [Selected Year]` as a boolean calc **In Selected Year** on Filters = True).
33. Fill **Stores Content**: **Store Map** (left, 60%) and a new **Ranked Stores** sheet: `Store ID` **then** `Store Name` on Rows (two stores are both named Meridian Portland, S002 in Oregon and S038 in Maine; ranking by name alone would merge them into a false $997,094.71 leader), `SUM(Line Total)` on Columns, sorted descending by `SUM(Line Total)`; `Channel` on Filters = **Store** (WEB would otherwise dwarf the bars at $21,886,208.83); **Top 10** via a `Store ID` filter → **Top** tab → By field, Top 10 by Line Total, Sum; charcoal bars; caption `Top 10 physical stores by revenue, all years`.
34. Visibility: select **Overview Content** (click any sheet inside it → arrow ▾ → **Select Container: Vertical**, or click it in the Item hierarchy). In the **Layout** tab tick **Control visibility using value** and pick **Show Overview**. Do the same for Products Content → **Show Products** and Stores Content → **Show Stores**. Two containers vanish.
35. **Dashboard → Actions… → Add Action → Change Parameter…**. Name `Tab: Overview`; Source Sheets: **Tab Overview** only; Run action on **Select**; Target Parameter **Active Tab**; Source Field **Tab Label Overview**, Aggregation **None**; Clearing the selection will **Keep current value**. **OK**. Repeat for `Tab: Products` and `Tab: Stores`.
36. Click **Products** in the tab row. Overview Content disappears, Products Content appears, and the Products tab turns forest. Click **Overview** to return.

> 📷 _Screenshot: the Meridian Template with the Products tab active (forest), the highlight table and the ranked bar for 2025 showing, and the Layout pane's Item hierarchy reading Page › Header Row, Tab Row, Body › Overview Content, Products Content, Stores Content._

> ✅ **Checkpoint C1:** On the **Stores** tab, Ranked Stores lists **S025 Meridian Grand Rapids $823,480.17** first and **S006 Meridian Los Angeles $782,301.61** tenth. If **Meridian Portland $997,094.71** is first, `Store ID` is missing from Rows (two stores share the name); if WEB **$21,886,208.83** is first, the `Channel` = Store filter is missing. The map shows 39 marks. Clicking a tab and then clicking empty canvas does **not** reset the tab (clearing = Keep current value).

### C3. Collapsible filter pane (keyboard-reachable)

37. Worksheet **Filter Toggle**: `Filter Toggle Label = IF [Show Filters] THEN "Hide filters" ELSE "Show filters" END` on Text, `Filter Toggle Value = NOT [Show Filters]` on **Detail**. Mark type Text, Tableau Book 10, forest text, hide title, Entire View. Drop it at the right end of **Header Row** with a fixed width of **120**.
38. At the bottom of the Dashboard pane choose **Floating** and drag a **Vertical** container to about **x 1080, y 120, w 300, h 320** (Layout tab). Rename **Filter Pane**. Background white, border 1 px `#CDDBC9`, inner padding 16.
39. From **Ranked Category**'s arrow ▾ → **Filters → Region**; drag the filter card into Filter Pane. Do the same for **Format** (Stores). Right-click each card → **Apply to Worksheets → All Using This Data Source**. In the Layout tab select Filter Pane → **Control visibility using value** → **Show Filters**. The pane disappears (Show Filters is False).
40. **Add Action → Change Parameter**: name `Toggle filters`, source **Filter Toggle**, run on Select, target **Show Filters**, source field **Filter Toggle Value**, aggregation None, clearing **Keep current value**. Click **Show filters**: the pane appears and the label flips to **Hide filters**. This works with a plain click and with keyboard focus plus Enter, unlike a Show/Hide button, which needs the mouse in Desktop (Alt + click). Also add the **Selected Year** parameter control to the pane (arrow ▾ → **Parameters → Selected Year**).

### C4. Role-based analyst zone

41. Create `Show Analyst Zone = ISMEMBEROF("Meridian Analysts") OR [Preview Role] = "Analyst"`. New worksheet **Detail Table**: `Store Name` on Rows, `Category` on Columns, `SUM(Line Total)` on Text, **Analysis → Totals → Show Row Grand Totals** and **Column Grand Totals**. Caption: `Detail: revenue by store and category. Analysts only.`
42. In **Body**, below Stores Content, add a **Vertical** container **Analyst Zone**, fixed height **240**, drop Detail Table in it, and set **Control visibility using value → Show Analyst Zone**. It vanishes (Preview Role = Viewer).
43. Add the **Preview Role** parameter control to Filter Pane. Switch it to **Analyst**: the detail table appears at the bottom of every tab. On Tableau Cloud, create a group **Meridian Analysts** (Users → Groups) and add yourself; sign in from Desktop (**Server → Sign In**) and the `ISMEMBEROF` half becomes true. **Server → Filter as User** lets you preview as another site user. Before publishing, remove the Preview Role control from the dashboard so viewers cannot flip it; the calc still works because the parameter stays at Viewer.
44. If `Show Analyst Zone` does not appear in the visibility dropdown in your version (user functions are session constants and are normally accepted), wrap it: `{ FIXED : MAX(ISMEMBEROF("Meridian Analysts")) } OR [Preview Role] = "Analyst"`.

### C5. Empty-state zone

45. Right-click the **Region** filter pill on any sheet that has it → **Add to Context** (the pill turns grey). Do the same for **Format**. A FIXED expression is computed after context filters, which is what makes the next calc respond to the user's filters.
46. Create:
    ```text
    No Rows  = { FIXED : COUNT([Order ID]) } = 0
    Has Rows = NOT [No Rows]
    Show Overview Content = [Show Overview] AND [Has Rows]
    Show Products Content = [Show Products] AND [Has Rows]
    Show Stores Content   = [Show Stores]   AND [Has Rows]
    Empty State Text = "No sales match the current filters. Clear Region or Format to continue."
    ```
47. Worksheet **Empty State**: `Empty State Text` on Text, Tableau Book 12, charcoal, centered, hide title, Entire View. Add a **Vertical** container **Empty Zone** at the top of **Body**, drop Empty State in it, visibility field **No Rows**. Change the three content containers' visibility fields to **Show Overview Content**, **Show Products Content**, **Show Stores Content**.
48. Test: open the filter pane, set **Format** to **Flagship** only, then **Region** to **Online** only. The WEB store's format is Online, so no row has both. Every chart container hides and the Empty State message shows. Clear Region: the charts return.

> 📷 _Screenshot: the template with the filter pane open, Format = Flagship and Region = Online, and only the header, tabs and the empty-state sentence visible._

> ✅ **Checkpoint C2:** With Preview Role = Analyst and no filters, Detail Table's grand total reads **$50,613,219.96**; with Format = Flagship + Region = Online the empty-state sentence shows and the KPI row is hidden; with Region = West only, KPI Revenue (2025) reads **$1,985,814.16**. If the empty state never appears, the filters are not context filters (step 45).

## Part D: Accessibility pass (≈10 min)

49. Run the contrast script from the repo root:
    ```bash
    python3 tableau/level-3/module-03-dashboard-design-systems/snippets/contrast_check.py
    ```
    It implements WCAG 2.1: relative luminance **L = 0.2126 R + 0.7152 G + 0.0722 B**, each sRGB channel linearised as `c/12.92` if `c ≤ 0.03928` else `((c + 0.055)/1.055)^2.4`; contrast = **(L₁ + 0.05) / (L₂ + 0.05)** with the lighter color on top. Thresholds: **4.5:1** normal text, **3:1** large text (≥ 18 pt, or 14 pt bold) and non-text marks, **7:1** AAA.
50. Copy the output into your notes. On white: forest **7.55:1**, moss **2.17:1**, slate **4.36:1**, amber **2.60:1**, sand **1.66:1**, berry **9.86:1**, teal **4.67:1**, charcoal **9.90:1**; caption grey `#5F6B6E` **5.50:1**. Sequential steps 1–7: 1.12, 1.44, 1.90, 2.55, 3.56, 5.12, 12.13. Diverging steps 1–7: 4.58, 2.60, 1.70, 1.13, 2.07, 4.36, 8.80. Conclusions for `design-system.md`: only **forest, berry, teal and charcoal** may carry text on white; **slate** may color marks (≥ 3:1) but not text; **moss, amber and sand** fail even the mark threshold on white, so they appear only as the 2nd, 4th and 5th categorical hues next to labelled bars, never alone on white and never as text. The KPI "down" state is amber on the arrow only; the number itself stays charcoal.
51. Font audit: **Format → Workbook** shows All = 10. Open **Format → Font** on each component and confirm nothing is below **9** (the Header caption is 9; everything else 10 or more). Fix any 8-pt axis you find.
52. Alt text and captions: every chart sheet already has a caption from Part B (**Worksheet → Show Caption**); captions are read by screen readers via View Data and appear in exports. For the dashboard's image or logo object, if you add one, open its settings (arrow ▾ → **Edit Image…**) and fill **Alt text**. If your Desktop version offers **Worksheet → Accessibility → Edit Alt Text…** (2023.x and newer), write one sentence per chart there as well, e.g. `Line chart of monthly revenue from January 2022 to October 2026, peaking in July 2025 at $1.59M.`
53. Keyboard test in Desktop presentation mode (**F7**): press **Tab** until the Trend Monthly sheet has focus, **Enter** to enter it, arrow keys to move between marks (the tooltip reads the value), **Esc** to leave. Tab to **Filter Toggle** and press **Enter**: the filter pane opens, which is why the toggle is a parameter action and not a Show/Hide button. Press **Ctrl + Shift + Enter** on a focused sheet: the **View Data** window opens, the screen-reader path to the numbers. Record pass/fail per step.

> ✅ **Checkpoint D:** `contrast_check.py` prints **9.90:1** for charcoal `#36454F` and **2.17:1** for moss `#97BC62` on white; `#333333`, the Level 1 text color, would be 12.63:1 (REFERENCE_NUMBERS says ≈ 12.6:1, same formula). Your keyboard test opens the filter pane without the mouse.

## Part E: Apply the template to web sessions in under 30 minutes (≈25 min, timed)

Start a timer. Priya wants a **Web Sessions Overview**. The template was built on sales; web sessions have no cost and no coordinates, so two components change and the rest re-map.

54. **File → Save As** `Meridian-Web-Sessions.twbx` (never retarget the library itself).
55. **Data → New Data Source → Text file** → `shared-data/data/L3-enterprise/web_sessions.csv`. On the Data Source page confirm `Converted` and `Added To Cart` are **Boolean** and `Session Start` is **Date & Time**. **Data → web_sessions → Extract Data… → Extract** (300,000 rows live from CSV would break the 3-second budget).
56. **Data → Replace Data Source…**. Current: **Meridian Sales (Certified)** (or your local extract); Replacement: **web_sessions**. **OK**. Every sheet now points at web sessions and most pills show a red **!** because no field names match.
57. Re-map the six template fields. In the Data pane, each missing field is listed in red; right-click it → **Replace References…** and pick the equivalent:

    | Template field | Web sessions field |
    |---|---|
    | `Order Date` | `Session Start` |
    | `Line Total` | `Revenue Attributed` |
    | `Order ID` | `Session ID` |
    | `Category` | `Landing Category` |
    | `Region` | `Channel` |
    | `Store Name` | `Device` |

    After each replacement the red mark disappears from every sheet that used the field.
58. Components with no equivalent: `Line Cost` has none, so open **Margin % Selected Year**, replace its formula with `SUM(IF YEAR([Session Start]) = [Selected Year] THEN INT([Converted]) END) / COUNTD(IF YEAR([Session Start]) = [Selected Year] THEN [Session ID] END)` and rename it **Conversion Rate Selected Year**; do the same for the prior-year version; the Margin tile is now a **Conversion** tile (relabel line 1 of its text). Delete **Store Map** from Stores Content (there are no coordinates); on **Ranked Stores** remove the red `Store ID` pill from Rows and the Top 10 filter (devices have no ID and there are only three), so the sheet now ranks `Device` and fills the container; rename the tab calc `Tab Label Stores = "Devices"` and `Show Stores = [Active Tab] = "Devices"` and update the Active Tab parameter list. Remove the **Format** filter from the pane (no such field); keep **Region**, now **Channel**.
59. Retitle: `Header Title = "Meridian Outfitters · Web Sessions Overview · " + STR([Selected Year])`; KPI line 1 `Sessions`, `Conversion`, `Attributed revenue`; captions reworded. Set **Selected Year** to **2026** and its list to 2025–2026. Rename the dashboard **Web Sessions Overview**.
60. Stop the timer and write the time in `design-system.md`. **Save**.

> 📷 _Screenshot: Web Sessions Overview, Overview tab, Selected Year 2026: Sessions 132,251 ▼ −21.2%, Conversion 6.3% ▼ −0.1 pts, Attributed revenue $1.8M ▼ −23.1%, monthly session trend and ranked landing categories._

> ✅ **Checkpoint E:** With **no year filter** (drop `Session ID` on a blank sheet): **COUNTD(Session ID) = 300,000**, `SUM(INT(Converted)) / COUNTD(Session ID)` = **6.38%**, `SUM(Revenue Attributed)` = **$4,042,829.24** (all three from REFERENCE_NUMBERS web tables). On the dashboard with Selected Year = **2026**: Sessions **132,251** vs 167,749 in 2025 (**▼ −21.2%**, 2026 is Jan–Oct), Conversion **6.33%** vs 6.43% (**▼ −0.1 pts**), Attributed revenue **$1,757,592.24** vs $2,285,237.00 (**▼ −23.1%**). Ranked (landing) categories: **Camping 43,046 sessions** first, Footwear 42,499 last; Devices tab: **Mobile 174,078**, Desktop 105,078, Tablet 20,844; the trend's highest month is **December 2025, 18,391 sessions, $250,336.86**. Target time: **under 30 minutes**.

## Part F: `design-system.md` (≈10 min; finish as homework if needed)

61. Copy `snippets/design-system-template.md` to your module folder as `design-system.md` and complete every table: the eight colors with their contrast ratios and the "may carry text?" column from Part D; the type scale and spacing tokens; the component table (sheet name, inputs, format notes); the three templates with audience, canvas and performance budget (Overview < 3 s / 6 sheets / 2,000 marks; Operational < 5 s / 8 / 5,000; Detail < 10 s / 10 / 20,000).
62. Write at least six usage rules and six do/don't pairs. Starters: *Do* assign palettes with Default Properties; *Don't* color single-measure bars by category. *Do* copy a component sheet and Replace Data Source; *Don't* rebuild a KPI tile. *Do* keep filters in context when an empty state is used; *Don't* use Show/Hide buttons as the only way to reach filters. *Do* set the diverging center explicitly; *Don't* use red–green for status.
63. Record Part E's time and the UX test plan from the lecture (5-second test questions, three tasks, heuristic review) as the next step before publishing.

## Wrap-up

- Save `Meridian-L3-M03.twbx` (design-system workbook with the Meridian Template) and copy it to `Meridian-Design-System.twbx` for the shared library; keep `Meridian-Web-Sessions.twbx` and `design-system.md`. On Tableau Cloud, publish the library to a project named **Design System** with permissions locked to the project and only the analytics team able to edit.
- What you built: a three-palette `Preferences.tps`; a library of nine component sheets plus Tokens documentation; a 1400 × 900 template with parameter-action tabs, a keyboard-reachable filter pane, a role-based analyst zone with a Desktop fallback and an empty-state zone; computed WCAG contrast ratios and an accessibility checklist; a second product built from the template in under 30 minutes; and the documentation that lets the team do the same.
- What's next: Module 4 (advanced calculations and scaffolding) drops densified, scaffolded and REGEXP-driven sheets into these templates.

## Stretch goals

1. **Swap a palette across every sheet by editing the .twb XML.** Save a copy of the Level 1 workbook as `.twb` (**File → Save As**, type *Tableau Workbook*), then run `python3 snippets/swap_palette.py Meridian-L1-M10-copy.twb Meridian-L1-M10-meridian.twb --from "Tableau 20" --to "Meridian" --tps snippets/Preferences.tps` and open the result in Desktop. — *Answer:* the script changes only the `palette` attribute of `<encoding type="palette">` elements and appends the three `<color-palette>` definitions to `<preferences>` so the workbook renders on Cloud without the `.tps`; it prints how many encodings changed (one per sheet that colored by a dimension with Tableau 20) and writes a `.bak`. Sheets whose colors were assigned per member (`<map to="#...">` children) keep their explicit mapping; those must be re-assigned in Desktop. Never run it on the library file itself.
2. **Device layout for the Overview tab.** **Dashboard → Device Preview → Add Tablet Layout**; set it to **Fit all** and remove the Filter Toggle and Analyst Zone from the tablet layout. — *Answer:* the KPI row stays on top, the trend and ranked bar stack vertically; hidden objects still load (performance budget counts them), and dynamic zone visibility still works because the parameter is shared.
3. **Operational template sketch.** Duplicate the Meridian Template as **Operational Template**, replace the KPI row with store attainment tiles from `targets_monthly.csv` (Module 2 of Level 2) and add a phone-sized separate dashboard (**Fixed 375 × 812**) with one KPI column. — *Answer:* the 2026 attainment to date is **94.03%** overall and **Portland ME (S038) 54.17%** was the worst store in 2025 (REFERENCE_NUMBERS, Level 2 capstone); status shows as shape ▲▼ plus color, never color alone.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Palettes missing from Edit Colors | `Preferences.tps` has an XML error, wrong folder, or `.tps.txt` extension; Tableau not restarted | Re-run the Python one-liner in step 2; check the folder and extension; restart Tableau |
| `Show Overview` not offered under Control visibility using value | Field is not boolean, or depends on the view (uses SUM without FIXED) | Use exactly `[Active Tab] = "Overview"`; parameters, constants, FIXED LODs and user functions qualify |
| Tab resets to Overview when clicking empty canvas | Change Parameter action's clearing behaviour is not Keep current value | Edit the action; set Clearing the selection will: **Keep current value** |
| Empty-state zone never appears | Region/Format filters are not context filters, so `{FIXED : COUNT(...)}` ignores them | Right-click each filter pill → **Add to Context** (grey pill) |
| Analyst zone hidden although you are in the group | `ISMEMBEROF` is false in Desktop when not signed in; group name misspelt | **Server → Sign In**, or set Preview Role = Analyst; check the group name on the site |
| After Replace Data Source, fields still red | Names differ between sources (none match here) | Right-click each red field → **Replace References…** and choose the equivalent (table in step 57) |
| KPI shows `#,##0` instead of `$11.8M` | Number format set on the field, not on the pill on Text | Right-click the pill on the Text shelf → **Format…** → Currency (Custom), Display Units Millions |
| Floating filter pane sits behind the body | Floating object order | Layout tab → select Filter Pane → arrow ▾ → **Floating Order → Bring to Front** |

## Answer key

All formulas used in this lab, in order (also in `snippets/calculations.txt`):

```text
-- Parameters: Selected Year (Integer, 2022–2026, 2025); Active Tab (String: Overview|Products|Stores, Overview);
--             Show Filters (Boolean, False); Preview Role (String: Viewer|Analyst, Viewer)

Revenue Selected Year = SUM(IF YEAR([Order Date]) = [Selected Year] THEN [Line Total] END)
Revenue Prior Year    = SUM(IF YEAR([Order Date]) = [Selected Year] - 1 THEN [Line Total] END)
Revenue YoY %         = ([Revenue Selected Year] - [Revenue Prior Year]) / [Revenue Prior Year]
Orders Selected Year  = COUNTD(IF YEAR([Order Date]) = [Selected Year] THEN [Order ID] END)
Orders Prior Year     = COUNTD(IF YEAR([Order Date]) = [Selected Year] - 1 THEN [Order ID] END)
Orders YoY %          = ([Orders Selected Year] - [Orders Prior Year]) / [Orders Prior Year]
Margin % Selected Year = (SUM(IF YEAR([Order Date]) = [Selected Year] THEN [Line Total] END)
                          - SUM(IF YEAR([Order Date]) = [Selected Year] THEN [Line Cost] END))
                         / SUM(IF YEAR([Order Date]) = [Selected Year] THEN [Line Total] END)
Margin % Prior Year    = same with [Selected Year] - 1
Margin Delta pts       = ([Margin % Selected Year] - [Margin % Prior Year]) * 100
KPI Arrow Revenue      = IF [Revenue YoY %] >= 0 THEN "▲" ELSE "▼" END      (Orders, Margin likewise)
KPI Direction Revenue  = [Revenue YoY %] >= 0

Header Title  = "Meridian Outfitters · Sales Overview · " + STR([Selected Year])
As Of Caption = "Source: Meridian Sales (Certified). Data through " + STR(MAX([Order Date])) + ". Design system v1.0"

Tab Label Overview = "Overview"      Tab Label Products = "Products"      Tab Label Stores = "Stores"
Is Active Overview = [Tab Label Overview] = [Active Tab]                   (Products, Stores likewise)
Show Overview = [Active Tab] = "Overview"   Show Products = [Active Tab] = "Products"   Show Stores = [Active Tab] = "Stores"
In Selected Year   = YEAR([Order Date]) = [Selected Year]

Filter Toggle Label = IF [Show Filters] THEN "Hide filters" ELSE "Show filters" END
Filter Toggle Value = NOT [Show Filters]

Show Analyst Zone = ISMEMBEROF("Meridian Analysts") OR [Preview Role] = "Analyst"
   (fallback: { FIXED : MAX(ISMEMBEROF("Meridian Analysts")) } OR [Preview Role] = "Analyst")

No Rows  = { FIXED : COUNT([Order ID]) } = 0
Has Rows = NOT [No Rows]
Show Overview Content = [Show Overview] AND [Has Rows]      (Products, Stores likewise)
Empty State Text = "No sales match the current filters. Clear Region or Format to continue."

-- Part E (web sessions)
Conversion Rate Selected Year = SUM(IF YEAR([Session Start]) = [Selected Year] THEN INT([Converted]) END)
                                / COUNTD(IF YEAR([Session Start]) = [Selected Year] THEN [Session ID] END)
Header Title = "Meridian Outfitters · Web Sessions Overview · " + STR([Selected Year])
```

Actions: `Tab: Overview`, `Tab: Products`, `Tab: Stores` (Change Parameter → Active Tab, source field the tab's label, None, Keep current value); `Toggle filters` (Change Parameter → Show Filters, source field Filter Toggle Value, None, Keep current value).

Replace References map (Part E): Order Date → Session Start; Line Total → Revenue Attributed; Order ID → Session ID; Category → Landing Category; Region → Channel; Store Name → Device.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | Three palettes listed: Meridian, Meridian Green, Meridian Amber-Slate; ordered ones offer Stepped Color |
| B1 | 2025: Revenue $11,815,659.61 ▲ 12.9%; Orders 25,485 ▲ 11.5%; Margin 46.09% ▲ 0.1 pts. 2026: $10,757,140.20 ▼ −9.0% |
| B2 | Water Sports $19,838,886.94 first; Water Sports × 2025 $4,634,831.55 darkest; Accessories × 2022 $461,713.59 lightest; July 2025 $1,590,105.83; 39 map marks |
| C1 | S025 Grand Rapids $823,480.17 first physical store; S006 Los Angeles $782,301.61 tenth (Portland merged = $997,094.71 is the Store ID mistake); tab does not reset on deselect |
| C2 | Detail grand total $50,613,219.96; Flagship + Online → empty state; West only, 2025 revenue $1,985,814.16 |
| D | Charcoal 9.90:1, forest 7.55:1, teal 4.67:1, slate 4.36:1, moss 2.17:1, amber 2.60:1, sand 1.66:1, berry 9.86:1 on white; `#333333` 12.63:1 |
| E | 300,000 sessions; 6.38%; $4,042,829.24. 2026: 132,251 (▼ −21.2% vs 167,749), 6.33% (vs 6.43%), $1,757,592.24 (▼ −23.1% vs $2,285,237.00). Camping 43,046; Mobile 174,078; Dec 2025 18,391 / $250,336.86 |
