# Module 08: Maps and spatial analysis

**Course:** Tableau · Level 2 · Module 08
**Time:** 60–70 min lecture + 80–90 min lab
**Start from:** `Meridian-L2-M07.twbx` (Module 7 workbook: the Meridian Sales extract with Sales related to Products, Stores, Customers and Dates, plus the Level 2 sets, parameters and actions)
**Deliver:** `Meridian-L2-M08.twbx` with worksheets **Store Catchment**, **GeoJSON Points**, **Distance to HQ**, **HQ Routes**, **State Revenue**, **State YoY**, **State Revenue Bars**, **Revenue Density**, **Trailhead Events** and **Catchment + Events**, a second data source **Meridian Spatial** (Stores unioned with the trailhead events), and the custom geographic role **Trailhead Event**. Module 9 continues in the same **Meridian Sales** source and leaves these sheets and the **Meridian Spatial** copy unchanged; the capstone reuses the **Store Catchment** two-layer recipe for its Sales vs target map.

## What this module is

Up to now location has been a label on a bar. This module makes it a field type you can draw, join on and calculate with. The lecture starts with how Tableau turns a city name into a dot (geographic roles, what geocodes offline, the unknown indicator, custom geocoding, and why coordinates provided in your data beat the ones Tableau generates), then builds the visual toolkit: symbol, filled and density maps; marks layers (2020.4+) with their order and selection controls; background map styles, the Map Layers pane and Map Options. The second half is the Level 2 material: spatial file formats (shapefile, GeoJSON, KML, TopoJSON, geodatabase), spatial joins on Intersects and Distance, and the nine spatial functions (MAKEPOINT, MAKELINE, DISTANCE, BUFFER, AREA, LENGTH, INTERSECTS, OUTLINE, SHAPETYPE), followed by path and origin–destination maps, the legacy dual-axis technique, Mapbox and WMS backgrounds, map performance, and the judgment call that closes the deck: a map answers *where*; a bar chart answers *how much*.

## Learning objectives

By the end of this module you will be able to:

1. **Assign** geographic roles, **read** the unknown indicator and **fix** ambiguous or unrecognised locations with Edit Locations, parent-level fields on Detail, or a custom geocoding import.
2. **Distinguish** generated from provided coordinates and **build** a spatial field with `MAKEPOINT` from Latitude/Longitude columns.
3. **Compose** a map from several marks layers (symbol, buffer polygon, custom points), **order** them and **disable selection** where needed, and **style** the base map with the Map Layers pane and Map Options.
4. **Connect** a GeoJSON spatial file, **relate** it to the Stores table and **map** its Geometry field; **explain** when a spatial join on Intersects is needed instead of a relationship.
5. **Write** `DISTANCE`, `BUFFER`, `MAKELINE` and `LENGTH` calculations and **verify** their results against stated reference values.
6. **Choose** between symbol, filled, density and bar visuals for a given question, and **justify** a diverging palette for a rate on a filled map versus a bar chart for a total.

## Prerequisites

- Modules 1–7 of Level 2, with `Meridian-L2-M07.twbx` saved; in particular relationships and the physical layer (Module 1), calculated fields and parameters (Level 1 Module 7, Level 2 Module 7), and dual axis (Level 1 Module 5). `lab.md` has a *Rejoining* section if the file is missing.
- Tableau Desktop 2025.x. Tableau Public works for every part except the custom geocoding import (Part G, steps G1–G3), which the lab marks as optional.
- Data: `shared-data/data/L1-core/` (already in the Module 7 workbook), `shared-data/data/L3-enterprise/stores.geojson`, and `snippets/trailhead_events.csv` from this folder.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 37 slides (41 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-2/module-08-maps-spatial/deck.json` |
| `module-08-maps-spatial-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `module-08-maps-spatial-slides.pptx` | The rendered deck (`node tools/build_all.js tableau/level-2` from the repository root; do not edit by hand) |
| `lab.md` | The lab: Parts A–G, checkpoints, troubleshooting, stretch goals, answer key |
| `quiz.md` | 12-question knowledge check with answer key; 4 questions in Certified Data Analyst style |
| `snippets/spatial.txt` | Every calculated field in the lab plus the expected values and the method used to compute them |
| `snippets/trailhead_events.csv` | Five fictional Meridian trailhead events (EventID, EventName, Location, EventDate, Latitude, Longitude) unioned into Stores in Part G |
| `snippets/geocoding/trailhead_event.csv` | The custom geocoding file (`Trailhead Event, Latitude, Longitude`); import the **folder** with Map → Geocoding → Import Custom Geocoding |

## How it fits the Meridian story

Marcus Oyelaran (VP Retail Operations) wants to see the store network as a network: how big each of the 39 physical stores is, what a 50 km catchment looks like around each, how far every store sits from the Denver head office, which states grew in 2025, and where five summer trailhead events fall relative to stores. The data supports all of it: `stores.csv` carries provided Latitude and Longitude (the WEB store shares Denver's coordinates, which is why the lab guards every map with `Channel = "Store"`), `stores.geojson` repeats the 39 stores as a spatial file, and the lab supplies the events. Every checkpoint is computed from the data by a stated method: revenue sums with pandas, distances with the haversine formula (R = 6,371 km), with a note that Tableau's geodesic `DISTANCE` differs by well under 1%.

## Checkpoints at a glance

| Sheet | Verify |
|---|---|
| Store Catchment | 39 marks; Grand Rapids $823,480.17, Portland ME $242,526.19; physical stores total $28,727,011.13; only the Denver and Boulder rings overlap (38.89 km apart) |
| GeoJSON Points | 39 marks from the Geometry field, same revenue values; SHAPETYPE = Point |
| Distance to HQ | Farthest Portland ME ≈ 2,894.9 km, Boston ≈ 2,841.3 km; nearest Boulder ≈ 38.9 km; average of 38 stores ≈ 1,574.4 km |
| HQ Routes | 38 lines; LENGTH equals DISTANCE |
| State Revenue / State YoY | 27 states; CA $3,095,628.83, CO $2,318,657.84, PA $1,561,465.17; YoY CA −2.27%, CO −1.41%, PA −4.72%, NC +6.99%, AZ +10.04%; OH −16.99% to VT +53.09%; ME null |
| Revenue Density | 39 weighted marks; hottest glow over the Northeast corridor |
| Catchment + Events | 5 events; inside a ring: Rocky Mountain Trail Fest (Boulder 45.58 km), Blue Ridge Paddle Weekend (Asheville 36.51 km) |

## What's next

Module 9 (Analytics pane and statistics) opens `Meridian-L2-M08.twbx` and works in the **Meridian Sales** source: it clusters the stores on revenue, average order value and units, adds trend lines, a forecast and MODEL_QUANTILE predictions. It does not change today's sheets or the **Meridian Spatial** copy, which exists only for the layered events map. The capstone's Sales vs target map reuses the two-layer recipe from **Store Catchment**.
