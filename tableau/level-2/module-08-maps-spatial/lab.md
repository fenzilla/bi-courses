# Lab 08: Store catchment — maps and spatial analysis

**Course:** Tableau · Level 2 · Module 08
**Time:** 80–90 minutes (Parts A–D ≈ 45 min; Parts E–G ≈ 40 min)
**Stakeholder request:** Marcus Oyelaran, VP Retail Operations, asks: "Show me the store network on a map: how big each store is, what a 50 km catchment looks like, how far every store sits from head office in Denver, which states grew last year, and where our five trailhead events this summer fall relative to stores."
**You will build:** a layered store catchment map from provided coordinates and from a GeoJSON file, distance and route calculations to HQ, a diverging filled map of state growth, a density map and a custom-geocoded event layer.
**Start from:** `Meridian-L2-M07.twbx` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M08.twbx`

> **Sheet and source names matter.** Module 9 opens `Meridian-L2-M08.twbx` and works in the **Meridian Sales** data source, so keep that source's name unchanged and build Part G on the **Meridian Spatial** copy as instructed, never on the main source. Name the sheets as written (**Store Catchment**, **Distance to HQ**, **State YoY** and the rest): Module 10 counts and records them in the workbook, and the capstone reuses the Store Catchment recipe for its two-layer map.

## Before you start

- Files needed: `shared-data/data/L3-enterprise/stores.geojson`, `tableau/level-2/module-08-maps-spatial/snippets/trailhead_events.csv` and the folder `snippets/geocoding/` (contains `trailhead_event.csv`). Everything else is already in the Module 7 workbook.
- Field names: this lab writes `[Line Total]`, `[Order Date]`, `[Store ID]`, `[Store Name]`, `[Channel]`, `[Region]`, `[State]`, `[Latitude]`, `[Longitude]`, `[Category]`. If your fields still carry the raw CSV names (`LineTotal`, `StoreID`...), use those.
- Concepts from the lecture this lab exercises, in deck order: geographic roles and the unknown indicator ("Built-in geographic roles", "What geocodes offline"); generated vs provided coordinates; map layers ("Map layers: several marks cards on one map"); map types ("Three native map types", "Symbol vs filled map"); spatial files and relationships ("Spatial file types", demo "Connect stores.geojson"); MAKEPOINT, DISTANCE, BUFFER, MAKELINE ("MAKEPOINT and DISTANCE", "BUFFER and MAKELINE"); density maps and performance ("Keeping maps fast"); custom geocoding ("Custom geocoding: import your own places"); the map-vs-bar judgment ("When a map is the wrong chart").
- **Spatial functions need an extract.** The Module 7 workbook uses an extract, so MAKEPOINT, BUFFER, DISTANCE and MAKELINE are available. On a live connection to the SQLite database they are greyed out.
- **Tableau Public users:** spatial functions, marks layers, spatial files and relationships all work in Tableau Public. The custom geocoding import in Part G (step G1) is a Tableau Desktop feature; if the **Map → Geocoding** menu is missing in your build, skip G1–G3 and continue from G4, which does not need it.
- All formulas are also in `snippets/spatial.txt`.

### Rejoining if you don't have the previous file

1. Open Tableau and connect to **Text file** → `shared-data/data/L1-core/sales_all.csv`.
2. On the Data Source page drag `products.csv` and `stores.csv` onto the canvas to create relationships (Sales–Products on ProductID; Sales–Stores on StoreID).
3. Rename: `LineTotal` → **Line Total**, `OrderDate` → **Order Date**, `StoreID` → **Store ID**, `StoreName` → **Store Name**. Rename the data source **Meridian Sales**.
4. **Data Source page → Extract** (top right) and create the extract. Spatial functions require it.
5. Go to Sheet 1. You can now start Part A.

---

## Part A: Symbol map with a 50 km buffer layer (≈15 min)

### A1. Roles and the store point

1. In the Data pane find **Latitude** and **Longitude** (from Stores). If they show a `#` icon rather than a globe, right-click each → **Geographic Role → Latitude** and **Geographic Role → Longitude**.
2. Right-click **Store Name** → **Geographic Role**. Note that Tableau offers *City* and other roles here; leave it as **None**. We will use the provided coordinates, not geocoding.
3. **Analysis → Create Calculated Field**. Name it **Store Point**:

```text
IF [Channel] = "Store" THEN MAKEPOINT([Latitude], [Longitude]) END
```

   Why the IF: the WEB store carries the Denver head-office coordinates, so a plain MAKEPOINT would draw a 40th point on top of the Denver store. A null geometry draws nothing, so this calc keeps online revenue off every map that uses it, with no filter needed.
4. Click **OK**. Store Point appears in the Data pane with a globe icon: it is a spatial field.

### A2. The symbol map

5. Create a new worksheet and rename it **Store Catchment**.
6. Double-click **Store Point**. Tableau builds a map: **Longitude (generated)** on Columns, **Latitude (generated)** on Rows, **COLLECT(Store Point)** on Detail. You see one dot: all 39 stores are collected into a single mark until you add a dimension.
7. Drag **Store ID** to **Detail** on the Marks card. Now 39 dots.
8. Drag **Line Total** to **Size**. Drag **Region** to **Color**. Drag **Store Name** to **Tooltip** (or Detail).
9. Click **Size** and move the slider to the right until the largest circle is about the size of a fingernail. Click **Color → Edit Colors**; pick the **Tableau 10** palette; set **Opacity** to about 80% and a white **Border**.

> 📷 _Screenshot: a US map with 39 coloured circles of nearly equal size in four regional colours; the status bar at the bottom reads 39 marks._

> ✅ **Checkpoint A1:** the status bar reads **39 marks**. Hover **Meridian Grand Rapids**: SUM(Line Total) = **$823,480.17** (REFERENCE_NUMBERS top store after WEB). Hover **Meridian Portland** in Maine (not Oregon): **$242,526.19**, the smallest. The 39 circles together represent **$28,727,011.13** (total revenue $50,613,219.96 minus Online $21,886,208.83); check it by duplicating the sheet as a crosstab and showing a column grand total.

### A3. The buffer layer

10. **Analysis → Create Calculated Field**, name **Catchment 50 km**:

```text
BUFFER([Store Point], 50, "km")
```

11. Drag **Catchment 50 km** from the Data pane onto the map canvas. As you drag toward the **top-left** of the map, a drop target labelled **Add a Marks Layer** appears. Drop it there.
12. The Marks card now shows two layers: **Catchment 50 km** (top) and **Store Point**. Each has its own card. Expand the **Catchment 50 km** layer and set its mark type to **Map** (the default for polygons), **Color** to a single light grey with **Opacity 30%**, and no border.
13. Drag **Store ID** to **Detail** inside the **Catchment 50 km** layer so each store has its own ring.
14. The rings currently cover the points. In the Marks card, drag the **Catchment 50 km** layer **below** the **Store Point** layer. The top of the list draws on top.
15. Right-click the **Catchment 50 km** layer name → **Disable Selection**. Now clicking a ring passes through to the store beneath.
16. Right-click the **Store Point** layer → **Rename** → **Stores**. Rename the other layer **50 km catchment**.

> 📷 _Screenshot: 39 translucent grey circles under the coloured store points; the Marks card lists layers "Stores" above "50 km catchment"._

> ✅ **Checkpoint A2:** zoom into Colorado (scroll wheel, or **Map → Map Options** and use the view toolbar). Exactly **two rings overlap: Denver and Boulder**, which are 38.89 km apart. Colorado Springs is 101.71 km from Denver, so its ring does not touch Denver's. No other pair of Meridian stores is within 100 km, so nowhere else on the map do rings overlap (computed with the haversine formula over all 741 store pairs).

17. **Map → Map Layers**. In the pane set **Style** to **Light**, **Washout** to about 40%, and tick **Terrain**; untick **Streets**. Close the pane.

## Part B: The same points from a spatial file (≈12 min)

18. **Data → New Data Source → Spatial file**. Browse to `shared-data/data/L3-enterprise/stores.geojson` and open it. Look at the Data Source page: columns **StoreID**, **StoreName**, **Region**, **Format** and **Geometry** (globe icon), **39 rows**. This is what a spatial table looks like. Leave this standalone source in place; it is handy for Stretch 1.
19. Now bring the file into the Meridian model. **Data → Meridian Sales → Edit Data Source**. In the left pane, under **Connections**, click **Add** → **Spatial file** → `stores.geojson` again.
20. Drag the **stores.geojson** table from the left pane onto the canvas and drop it next to **Stores**. In the relationship editor choose **Store ID** (Stores) = **StoreID** (stores.geojson). Tableau shows a noodle, not a Venn diagram: this is a relationship.
21. Rename the fields from the GeoJSON table so you can tell them apart: right-click **StoreName** (stores.geojson) → Rename → **Store Name (geo)**.
22. Create a new worksheet **GeoJSON Points**. Double-click **Geometry**. A map with one collected mark appears, with no Latitude or Longitude columns involved anywhere.
23. Drag **Store Name (geo)** to **Detail** → 39 marks. Drag **Line Total** to **Size** and **Region** (from Stores) to **Color**.

> ✅ **Checkpoint B1:** **39 marks**; **Meridian Grand Rapids** reads **$823,480.17**, the same as Checkpoint A1. The WEB row of Stores has no match in the GeoJSON and so does not appear. Revenue flows through the relationship Stores → Sales exactly as before.

24. Prove the two paths coincide. Go back to **Store Catchment**, drag **Geometry** onto the **Add a Marks Layer** target. In the new layer set the mark type to **Circle**, Color black, **Opacity 100%**, Size small, and drag **Store Name (geo)** to Detail. Every black dot sits dead centre of a coloured circle: the file's coordinates match the CSV's.
25. Right-click the **Geometry** layer → **Hide** (keep it for the screenshot) or **Remove**. Create a calculated field **Shape Type** = `SHAPETYPE([Geometry])` and drop it on Detail in the GeoJSON Points sheet; the tooltip reads **Point** for every store.

> ✅ **Checkpoint B2:** the black dots are concentric with the coloured circles for all 39 stores; `SHAPETYPE([Geometry])` returns **Point**.

## Part C: Distance from every store to HQ (≈10 min)

26. **Analysis → Create Calculated Field**, name **Km to HQ**:

```text
DISTANCE(MAKEPOINT([Latitude], [Longitude]), MAKEPOINT(39.7392, -104.9903), "km")
```

   Head office is at 39.7392, −104.9903, which is also the Denver store's position. Latitude goes first in MAKEPOINT.
27. New worksheet **Distance to HQ**. Drag **Store Name** to **Rows**, **Km to HQ** to **Columns**. Tableau aggregates it as SUM; with one row per store that is harmless, but change it to **AVG** (right-click the pill → Measure → Average) to be correct if a store ever had two rows.
28. Drag **Channel** to **Filters** and keep **Store**. Drag **Store ID** to Filters → **Exclude S013** (Denver, 0 km). You should have 38 bars.
29. Sort descending (toolbar sort button). Drag **Region** to **Color**. Drag **Line Total** to **Tooltip**.

> 📷 _Screenshot: 38 horizontal bars from Portland ME (≈2,895 km) at the top down to Boulder (≈39 km) at the bottom, coloured by region; East stores cluster at the top._

> ✅ **Checkpoint C:** farthest store **Meridian Portland (Maine) ≈ 2,894.9 km**, then **Boston ≈ 2,841.3 km**; nearest **Boulder ≈ 38.9 km**, then **Colorado Springs ≈ 101.7 km**. Show a grand total (**Analysis → Totals → Show Column Grand Totals**, set to Average): **≈ 1,574.4 km** over the 38 stores. These reference values use the haversine formula with an Earth radius of 6,371 km; Tableau's DISTANCE is geodesic on the WGS84 ellipsoid, so expect agreement to within about 0.5% (a few kilometres on the longest bars), not to the decimal.

## Part D: Origin–destination lines from HQ (≈8 min)

30. **Analysis → Create Calculated Field**, name **HQ to Store**:

```text
MAKELINE(MAKEPOINT(39.7392, -104.9903), MAKEPOINT([Latitude], [Longitude]))
```

31. New worksheet **HQ Routes**. Double-click **HQ to Store**. A map appears with one collected line mark. Drag **Store ID** to **Detail**.
32. Drag **Channel** to Filters → keep **Store**; add **Store ID** to Filters → **Exclude S013**. The Denver store's line would run from HQ to itself, a zero-length geometry that renders as nothing or a dot.
33. Drag **Region** to **Color**. Set **Size** small. Long lines curve: MAKELINE follows the great circle, so Denver → Boston bows north.
34. Drag **Store Point** onto **Add a Marks Layer** so the destinations show as circles; put **Store ID** on that layer's Detail and **Line Total** on its Size.
35. Create **Route Length km** = `LENGTH([HQ to Store], "km")` and add it to the line layer's Tooltip as AVG.

> 📷 _Screenshot: 38 curved lines fanning out of Denver to every store, coloured by region, with circles at each destination._

> ✅ **Checkpoint D:** the line layer shows **38 marks**. Hover the Portland (Maine) line: **Route Length km ≈ 2,894.9**, identical to Km to HQ in Part C. LENGTH of a MAKELINE equals DISTANCE between its endpoints.

## Part E: Filled map of state revenue and a diverging YoY map (≈15 min)

### E1. Revenue by state

36. New worksheet **State Revenue**. Drag **State** to **Detail**. Tableau geocodes the two-letter codes with the State/Province role and draws a map (if it does not, right-click State → Geographic Role → State/Province). Change the mark type to **Map** (filled).
37. Drag **Channel** to Filters → keep **Store** (otherwise WEB adds $21.9M to Colorado). Drag **Line Total** to **Color**.
38. Check the bottom-right corner of the map: there should be **no unknown indicator**. If one appears, click it → **Edit Locations** and inspect which code did not match; then **Country/Region → Fixed → United States**.

> ✅ **Checkpoint E1:** **27 marks** (27 states have stores). Hover **California: $3,095,628.83** (4 stores), **Colorado: $2,318,657.84** (3 stores, WEB excluded), **Pennsylvania: $1,561,465.17** (2 stores). Method: SUM of LineTotal where Channel = Store, grouped by the store's State.

39. Notice the problem the lecture warned about: Montana (one store, $811,083.59) colours a huge shape while Pennsylvania (two stores, nearly twice the revenue) colours a small one. Totals on areas mislead. Keep this sheet as the "before".

### E2. Year-over-year growth by state

40. Create three calculated fields:

```text
// Revenue 2024
SUM(IF YEAR([Order Date]) = 2024 THEN [Line Total] END)
```

```text
// Revenue 2025
SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)
```

```text
// YoY % 2025 vs 2024
[Revenue 2025] / [Revenue 2024] - 1
```

41. Duplicate **State Revenue** (right-click the tab → Duplicate) and rename the copy **State YoY**. Replace **SUM(Line Total)** on Color with **YoY % 2025 vs 2024**. Right-click the pill → **Format** → Numbers → Percentage, 2 decimals (or set the default number format on the field).
42. Click **Color → Edit Colors**. Choose **Red-Blue Diverging** (or Orange-Blue Diverging) and tick **Use Full Color Range**. Click **Advanced** and set **Center** to **0** so that red means decline and blue means growth. Click OK.
43. Drag **Revenue 2024** and **Revenue 2025** to **Tooltip**.

> 📷 _Screenshot: a red-to-blue state map; Vermont deep blue, Ohio deep red, California and Colorado pale red, Maine grey/uncoloured._

> ✅ **Checkpoint E2:** the five largest states by revenue read **CA −2.27%**, **CO −1.41%**, **PA −4.72%**, **NC +6.99%**, **AZ +10.04%**. The extremes are **Ohio −16.99%** and **Vermont +53.09%** (Burlington opened June 2024, so 2025 is its first full year). **Maine** shows **no colour**: the Portland ME store opened in June 2025, Revenue 2024 is null and the division returns null. **26 coloured states + 1 null.** Method: per state, SUM(LineTotal) for order year 2025 divided by the same for 2024, minus 1, Channel = Store.

### E3. The honest companion

44. New worksheet **State Revenue Bars**: **State** on Rows, **Line Total** on Columns, Channel = Store filter, sorted descending. This takes ten seconds and answers "which state is biggest" exactly, which the filled map cannot. In Module 9 you will place the map and the bar side by side with a filter action.

## Part F: Density map weighted by revenue (≈8 min)

45. New worksheet **Revenue Density**. Double-click **Store Point**, then drag **Store ID** to **Detail**. 39 circles.
46. On the Marks card change the mark type from Automatic to **Density**. The circles become soft glows.
47. Drag **Line Total** to **Color**. With the Density mark type, a measure on Color becomes the **weight** of each point, so a high-revenue store contributes more heat than a low-revenue one.
48. Click **Color**: choose the **Density Multi-color** palette (or a single-hue one for a light base map), and move the **Intensity** slider to about 70%. Click **Size** and widen the smoothing radius until neighbouring stores merge.
49. Zoom to the whole US. The hottest patch is the **Northeast corridor** (Albany, Boston, New York, Philadelphia, Pittsburgh within a few hundred km of each other) and the **Colorado Front Range** (Denver, Boulder, Colorado Springs).

> ✅ **Checkpoint F:** the status bar still reads **39 marks**; density is computed at render time from those 39 weighted points. The darkest glow sits over the Northeast, not over Grand Rapids, even though Grand Rapids is the single largest store, because density shows concentration rather than individual size.

50. **Performance aside (optional, 2 min):** drag **Order Line ID** to Detail. The status bar jumps to **95,912 marks** (the number of physical-store order lines) and the sheet visibly slows. The picture barely changes. Remove **Order Line ID** again: aggregate to the store and let the weight carry the revenue. This is the first card of the "Keeping maps fast" slide in practice.

## Part G: Custom geocoding and a third layer of trailhead events (≈15 min)

Marcus's events team runs five "Meridian trailhead events" this summer. The sites have names Tableau has never heard of, so we teach Tableau where they are, then plot them over the catchment map.

### G1–G3. Import custom geocoding (Tableau Desktop)

51. Open `snippets/geocoding/trailhead_event.csv` in a text editor and read it: a header **Trailhead Event, Latitude, Longitude** and five rows. The first column's header becomes the new geographic role's name; the Latitude and Longitude headers are mandatory and must be spelled exactly so.
52. **Map → Geocoding → Import Custom Geocoding**. Click the **...** button and select the **folder** `snippets/geocoding/` (not the file: Tableau imports every CSV in the folder as a role). Click **Import**. Tableau rebuilds its local geocoding data; this takes up to a minute.
53. Check it worked: **Map → Geocoding** now offers **Remove Custom Geocoding**, and when you right-click any text field → **Geographic Role**, a new entry **Trailhead Event** appears in the list.

### G4. Bring the events into the model

54. We need the event rows and the store rows in one data source, because all marks layers of a map must come from the same data source. To keep the main source clean for Module 9, work on a copy: in the Data pane right-click **Meridian Sales** → **Duplicate**. Rename the copy **Meridian Spatial** (right-click → Rename).
55. **Data → Meridian Spatial → Edit Data Source**. Under **Connections** click **Add** → **Text file** → `snippets/trailhead_events.csv`.
56. On the canvas, **double-click the Stores logical table** to open its physical layer. Drag **trailhead_events.csv** from the left pane and drop it on the **"Drag table here to union"** target just beneath `stores.csv`. Click the pencil on the union if you want to confirm: two tables, matching columns **Latitude** and **Longitude** merge automatically; **EventID, EventName, Location, EventDate** are new columns, null for store rows; **Store ID, Channel, Region...** are null for event rows. A field **Table Name** appears.
57. If Tableau prompts that the extract must be refreshed, click **Refresh** (or **Data → Meridian Spatial → Extract → Refresh**). Close the physical layer.
58. Right-click **EventName** → **Geographic Role → Trailhead Event** (the role you imported). Skip this step if you skipped G1–G3.

### G5. Plot the events

59. New worksheet **Trailhead Events**, using **Meridian Spatial**. Double-click **EventName**. Because it carries the custom role, Tableau geocodes it from your imported coordinates and draws **5 points** using **Latitude (generated)** and **Longitude (generated)**, exactly as it would for a City. (If you skipped the import, use the calc in the next step instead.)
60. Create a calculated field **Event Point** in Meridian Spatial:

```text
IF [Table Name] = "trailhead_events.csv" THEN MAKEPOINT([Latitude], [Longitude]) END
```

61. New worksheet **Catchment + Events** from **Meridian Spatial**. Rebuild the catchment map in three drags: double-click **Store Point** (it exists in the copy), **Store ID** to Detail, **Line Total** to Size, **Region** to Color. Drag **Catchment 50 km** onto **Add a Marks Layer**, add **Store ID** to its Detail, set opacity 30%, move it to the bottom, Disable Selection. Store Point and Catchment 50 km are null for event rows (Channel is null), so no filter is needed.
62. Drag **Event Point** onto **Add a Marks Layer**. In its card: mark type **Shape**, pick a **star**, Color dark orange, Size medium; **EventName** to **Label** and **Location** and **EventDate** to Tooltip. Event Point is null for store rows, so this layer shows only the 5 events.
63. Order the layers: **Events** on top, **Stores**, then **50 km catchment**. Rename them.

> 📷 _Screenshot: the catchment map with five labelled orange stars; the Estes Park star sits inside the Boulder/Denver rings, the Lake Lure star inside Asheville's ring, the other three outside every ring._

> ✅ **Checkpoint G:** the Events layer shows **5 marks**. Visually, **two events fall inside a 50 km ring**: **Rocky Mountain Trail Fest** (Estes Park, 45.58 km from Boulder) and **Blue Ridge Paddle Weekend** (Lake Lure, 36.51 km from Asheville). **Sierra Alpine Clinic** sits just outside Reno's ring (51.67 km); **Cascade Summit Run** is 94.29 km from Seattle and **Moab Desert Trek** 315.13 km from Salt Lake City. (Haversine distances; Stretch 1 confirms them with a spatial join.)

## Wrap-up

- Save as `Meridian-L2-M08.twbx` (**File → Save As**, type Packaged Workbook). The packaged file carries the extract, the GeoJSON, the events CSV and the custom geocoding.
- What you built: a layered symbol-plus-buffer map from provided coordinates; the same points from a GeoJSON spatial table related on StoreID; DISTANCE, MAKELINE and LENGTH to head office; a filled map that misleads on totals and a diverging one that works on YoY %; a density map weighted by revenue; a custom geographic role and a three-layer map with events.
- What's next: Module 9 (Analytics pane and statistics) opens this file and continues in the **Meridian Sales** source: it clusters stores on revenue, average order value and units, forecasts revenue and fits trend lines. Nothing from today is changed; the **Meridian Spatial** copy is used only by the layered events map.

## Stretch goals

1. **Spatial join: which events intersect a store catchment?** Use the standalone **stores.geojson** source from step 18: **Edit Data Source → Add → Text file → trailhead_events.csv**; double-click the logical table to open the physical layer; drag trailhead_events.csv beside it to create a **join**. In the join dialog choose **Create Join Calculation** on the left and enter `BUFFER([Geometry], 50, "km")`; on the right enter `MAKEPOINT([Latitude], [Longitude])`; click the operator and choose **Intersects**; inner join. — *Answer:* the joined table has **2 rows**: Rocky Mountain Trail Fest ↔ Meridian Boulder and Blue Ridge Paddle Weekend ↔ Meridian Asheville. If your release does not accept BUFFER inside a join calculation, use a cross join instead (join calculation `1` = `1` on both sides → 39 × 5 = 195 rows) and a calculated field `DISTANCE([Geometry], MAKEPOINT([Latitude],[Longitude]), "km") <= 50` as a filter; the same two pairs survive, and the 195-row table also shows Sierra Alpine Clinic at 51.67 km from Reno just missing the cut. If your release offers a **Distance** join operator, try it with 50 km and compare.
2. **Dual-axis pie map (the pre-layer technique).** New sheet from Meridian Sales: Longitude on Columns, Latitude on Rows (both as AVG, or as dimensions), **Store ID** on Detail, Channel = Store filter. Drag **Longitude** to Columns a second time; right-click the second pill → **Dual Axis**. On the second Marks card set type **Pie**, **Category** on Color, **Line Total** on **Angle** and on **Size**. — *Answer:* every store shows a pie with Water Sports as the biggest slice. Denver's mix: Water Sports 39.58%, Camping 14.72%, Climbing 11.78%, Apparel 9.67%, Footwear 9.67%, Hiking 8.75%, Accessories 5.83%. Note how much fiddlier this is than a layer; it survives mainly for pie marks.
3. **Parameter-driven radius.** Create a parameter **Radius km** (integer, range 10–500, step 10, current 50) and a calc **Catchment (param)** = `BUFFER([Store Point], [Radius km], "km")`. Replace the buffer layer with it and show the parameter. — *Answer:* at 60 km the Denver and Colorado Springs rings begin to overlap (the stores are 101.71 km apart, so two 60 km rings meet); at 100 km Denver, Boulder and Colorado Springs form one connected blob, and in the Northeast Albany–Boston (223 km apart) still do not touch; by 150 km Burlington, Albany, Boston, New York and Philadelphia merge into one continuous shape (Pittsburgh, 414 km from Philadelphia, stays separate). `AREA([Catchment (param)], "km")` at 50 km ≈ 7,854 km² (π × 50²).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| MAKEPOINT, BUFFER or DISTANCE is greyed out / "not supported by this data source" | Live connection to SQLite or another source without spatial support | Create an extract: **Data → Meridian Sales → Extract Data** |
| Stores land in the Indian Ocean or Antarctica | Latitude and Longitude swapped in MAKEPOINT | MAKEPOINT takes latitude first: `MAKEPOINT([Latitude],[Longitude])` |
| A single dot in the middle of nowhere, or one giant circle | No dimension on Detail, so coordinates are summed/collected across stores | Put **Store ID** on Detail; if Latitude/Longitude are on shelves, set them to AVG |
| Scatter plot with axes instead of a map | Latitude/Longitude columns lack the geographic roles | Right-click each → **Geographic Role → Latitude / Longitude** |
| Clicking a store selects the grey ring | Buffer layer is above the points or has selection enabled | Drag the layer to the bottom of the Marks card; right-click → **Disable Selection** |
| "Fields from a different data source cannot be added as a marks layer" | Events connected as a separate data source | All layers must share one data source: union the events into Stores as in Part G, step 56 |
| Colorado reads about $24M on the State map | WEB (Online, Denver) is included | Add **Channel = Store** to Filters |
| Maine coloured instead of blank on State YoY | The YoY calc used ZN() or 0 for 2024 | Leave the division as `[Revenue 2025] / [Revenue 2024] - 1`; null is the honest answer for a store with no 2024 |
| The 40th mark appears on the Store Catchment map | Store Point calc missing the `IF [Channel] = "Store"` guard | Edit **Store Point** to the formula in step 3 |
| Extract warning after adding the union | The duplicated source is an extract and its schema changed | Click **Refresh** when prompted, or **Data → Meridian Spatial → Extract → Refresh** |
| Trailhead Event role not offered | Import pointed at the file rather than the folder, or Tableau Public | Re-run **Map → Geocoding → Import Custom Geocoding** on the folder; in Public skip to step 60 |

## Answer key

All calculated fields used in this lab, in order:

```text
// Store Point
IF [Channel] = "Store" THEN MAKEPOINT([Latitude], [Longitude]) END

// Catchment 50 km
BUFFER([Store Point], 50, "km")

// Shape Type
SHAPETYPE([Geometry])

// Km to HQ
DISTANCE(MAKEPOINT([Latitude], [Longitude]), MAKEPOINT(39.7392, -104.9903), "km")

// HQ to Store
MAKELINE(MAKEPOINT(39.7392, -104.9903), MAKEPOINT([Latitude], [Longitude]))

// Route Length km
LENGTH([HQ to Store], "km")

// Revenue 2024
SUM(IF YEAR([Order Date]) = 2024 THEN [Line Total] END)

// Revenue 2025
SUM(IF YEAR([Order Date]) = 2025 THEN [Line Total] END)

// YoY % 2025 vs 2024
[Revenue 2025] / [Revenue 2024] - 1

// Event Point   (Meridian Spatial source)
IF [Table Name] = "trailhead_events.csv" THEN MAKEPOINT([Latitude], [Longitude]) END

// Stretch 1 join calculations
BUFFER([Geometry], 50, "km")            Intersects            MAKEPOINT([Latitude], [Longitude])
// Stretch 1 fallback
DISTANCE([Geometry], MAKEPOINT([Latitude], [Longitude]), "km") <= 50

// Stretch 3
BUFFER([Store Point], [Radius km], "km")
```

Checkpoint values (method: pandas over `sales_all.csv` joined to `stores.csv`; distances by the haversine formula, R = 6,371.0088 km; Tableau's geodesic DISTANCE will differ by < 0.5%):

| Checkpoint | Expected |
|---|---|
| A1 | 39 marks; Grand Rapids $823,480.17; Portland ME $242,526.19; all physical stores $28,727,011.13 |
| A2 | Only Denver and Boulder rings overlap (38.89 km apart); Colorado Springs–Denver 101.71 km |
| B1 | 39 marks from Geometry; Grand Rapids $823,480.17 |
| B2 | GeoJSON points coincide with CSV points; SHAPETYPE = Point |
| C | Farthest Portland ME ≈ 2,894.9 km, Boston ≈ 2,841.3 km; nearest Boulder ≈ 38.9 km, Colorado Springs ≈ 101.7 km; average of 38 stores ≈ 1,574.4 km |
| D | 38 lines; Route Length km = Km to HQ |
| E1 | 27 states; CA $3,095,628.83; CO $2,318,657.84; PA $1,561,465.17 |
| E2 | CA −2.27%, CO −1.41%, PA −4.72%, NC +6.99%, AZ +10.04%; min OH −16.99%, max VT +53.09%; ME null |
| F | 39 marks; hottest glow over the Northeast corridor; 95,912 marks if Order Line ID is on Detail |
| G | 5 events; inside a ring: Rocky Mountain Trail Fest (Boulder 45.58 km), Blue Ridge Paddle Weekend (Asheville 36.51 km) |
| Stretch 1 | 2 joined rows (Boulder–Trail Fest, Asheville–Paddle Weekend); Sierra Alpine Clinic 51.67 km from Reno |
| Stretch 2 | Denver pie: Water Sports 39.58%, Camping 14.72%, Climbing 11.78%, Apparel 9.67%, Footwear 9.67%, Hiking 8.75%, Accessories 5.83% |
