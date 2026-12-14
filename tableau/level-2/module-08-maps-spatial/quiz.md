# Module 08 knowledge check: Maps and spatial analysis

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains: Connect to and transform data; Explore and analyze data; Create content).

1. Which of these does Tableau Desktop do **without** an internet connection?
   - A. Download background map tiles for the Streets style
   - B. Geocode a City field into generated Latitude and Longitude
   - C. Load a Mapbox style you have not imported before
   - D. Query a WMS server for a flood-zone layer

2. True or false: the italic fields **Latitude (generated)** and **Longitude (generated)** can be referenced inside a calculated field such as `MAKEPOINT([Latitude (generated)], [Longitude (generated)])`.

3. **[TDA]** A map shows a grey badge reading **2 unknown** in the lower right corner. Which action would place those rows at 0° latitude, 0° longitude rather than fixing or removing them?
   - A. Edit Locations
   - B. Filter Data
   - C. Show Data at Default Position
   - D. Change the geographic role to City

4. You want Tableau to recognise a column of sales-territory codes (T01, T02, ...) as a geographic role. Which file layout does **Map → Geocoding → Import Custom Geocoding** require?
   - A. A CSV whose first column header names the new role and which also contains columns named exactly Latitude and Longitude
   - B. A GeoJSON file with one feature per territory
   - C. A shapefile placed in My Tableau Repository
   - D. An Excel sheet with columns Territory, X, Y

5. **[TDA]** Which calculation returns a **polygon** representing a 25-mile radius around each store, given numeric `[Latitude]` and `[Longitude]` fields?
   - A. `DISTANCE(MAKEPOINT([Latitude],[Longitude]), 25, "miles")`
   - B. `BUFFER(MAKEPOINT([Latitude],[Longitude]), 25, "miles")`
   - C. `AREA(MAKEPOINT([Latitude],[Longitude]), "miles")`
   - D. `MAKELINE(MAKEPOINT([Latitude],[Longitude]), 25)`

6. In a map with several marks layers, which statement is correct?
   - A. Layers can come from different data sources as long as they share a field name
   - B. The layer at the top of the Marks card list is drawn on top of the others
   - C. Each layer must use the same mark type
   - D. Filters on the Filters shelf apply only to the first layer

7. True or false: a spatial join on **Intersects** is created in the physical layer (the join canvas), not in the logical layer where relationships are drawn.

8. **[TDA]** Marcus wants a map coloured by **year-over-year revenue growth %** by state, where declines are instantly distinguishable from growth. Which choice is best?
   - A. Filled map, sequential palette (light to dark blue)
   - B. Filled map, diverging palette with the centre set to 0
   - C. Symbol map, circles sized by growth %
   - D. Density map weighted by growth %

9. Which function tells you whether a spatial file contains points, lines or polygons before you build a view?
   - A. `OUTLINE`
   - B. `SHAPETYPE`
   - C. `LENGTH`
   - D. `INTERSECTS`

10. **[TDA]** A density map of 95,000 individual order lines renders slowly. Which change keeps the picture essentially the same while cutting the work most?
    - A. Switch the background style from Light to Satellite
    - B. Remove the row-level ID from Detail so marks aggregate to the 39 stores, and put the revenue measure on Color as the weight
    - C. Add a second marks layer with the same field
    - D. Turn off Allow Pan and Zoom in Map Options

11. **Scenario.** Dana asks for "a map of which stores had the highest revenue in 2025" for the board pack. Which chart should you propose, and how would you justify it in one or two sentences? Would your answer change if she instead asked where the network has coverage gaps?

12. **Scenario.** You connect `trailhead_events.csv` as a new data source and try to drag its point field onto the **Add a Marks Layer** target of the store map, but Tableau refuses. Explain why, and describe how Lab 8 got the events onto the same map anyway.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Geocoding uses a database installed with Desktop; map tiles, Mapbox and WMS all need a connection. |
| 2 | False | Generated fields cannot be used in calculations; use the provided Latitude/Longitude columns, which is why Meridian's Stores table carries them. |
| 3 | C | Show Data at Default Position stacks unknown rows at 0,0 off West Africa; Edit Locations fixes them and Filter Data removes them. |
| 4 | A | Custom geocoding imports a folder of CSVs; each file's first column header becomes the role name and the file must contain Latitude and Longitude columns. |
| 5 | B | BUFFER takes a point, a radius and a unit and returns a polygon. DISTANCE needs two geometries and returns a number; AREA measures an existing polygon; MAKELINE needs two points. |
| 6 | B | Layer order is draw order with the top of the list on top. All layers must share one data source; mark types are independent; shelf filters apply to every layer. |
| 7 | True | Intersects (and the newer Distance operator) are join operators chosen in the join dialog; relationships only support equality on fields. |
| 8 | B | A percentage is a ratio, so a filled map is appropriate; a diverging palette centred on zero separates decline (one hue) from growth (the other). Sequential palettes hide the sign; sized circles and density are for magnitudes and concentration. |
| 9 | B | SHAPETYPE returns Point, Line, Polygon or Mixed for a geometry field. |
| 10 | B | Density is computed from marks at render time; 39 weighted store points give the same concentration picture as 95,000 row-level points at a fraction of the cost. |
| 11 | — | Model answer: a sorted bar chart of 2025 revenue by store (or state), because the question is a ranking of magnitudes and bar length on a common baseline is read exactly, whereas circle size or area colour on a map is approximate and spends most pixels on empty land. If Dana asks about coverage gaps, the answer is about location, so the map (store points with buffer rings) is right; the course rule is "map the where, chart the how much". |
| 12 | — | Model answer: all marks layers of a map must come from the same data source, so a field from a second data source cannot be added as a layer. The lab duplicated the Meridian source, unioned `trailhead_events.csv` into the Stores table in the physical layer (matching Latitude/Longitude columns merge; Table Name distinguishes rows), and built `Event Point` as `IF [Table Name] = "trailhead_events.csv" THEN MAKEPOINT([Latitude],[Longitude]) END`, which is null for store rows, so the layer shows only the five events while `Store Point` (guarded by `[Channel] = "Store"`) stays null for event rows. |
