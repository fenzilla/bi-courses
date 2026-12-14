# Meridian reference numbers (answer-key values)

Computed from the generated data by `generator/reference_numbers.py`. Quote these in labs so students can verify their work. Revenue = SUM(LineTotal); Cost = SUM(LineCost); Margin = Revenue - Cost.

## Grand totals

|                           | Value                   |
|:--------------------------|:------------------------|
| Revenue                   | $50,613,219.96          |
| Cost                      | $27,320,441.90          |
| Margin                    | $23,292,778.06          |
| Margin %                  | 46.02%                  |
| Order lines               | 169,502                 |
| Orders (distinct OrderID) | 108,695                 |
| Units                     | 210,224                 |
| Average order value       | $465.64                 |
| Average line discount     | 7.29%                   |
| Customers who purchased   | 22,726 of 24,000        |
| First / last order date   | 2022-01-01 / 2026-10-31 |


### Revenue by year (2026 is Jan–Oct only)

|   Year |       Revenue |         Cost |    Orders |     Lines |     Units |   Margin % |   YoY % |
|-------:|--------------:|-------------:|----------:|----------:|----------:|-----------:|--------:|
|   2022 |  8,207,620.96 | 4,438,423.07 | 17,937.00 | 27,933.00 | 34,633.00 |      45.92 |  nan    |
|   2023 |  9,366,952.25 | 5,064,807.41 | 20,467.00 | 31,924.00 | 39,625.00 |      45.93 |   14.13 |
|   2024 | 10,465,846.94 | 5,650,220.33 | 22,860.00 | 35,749.00 | 44,211.00 |      46.01 |   11.73 |
|   2025 | 11,815,659.61 | 6,370,355.47 | 25,485.00 | 39,694.00 | 49,357.00 |      46.09 |   12.90 |
|   2026 | 10,757,140.20 | 5,796,635.62 | 21,946.00 | 34,202.00 | 42,398.00 |      46.11 |   -8.96 |


### Revenue by category (all years)

| Category     |       Revenue |     Units |     Lines |   Share % |
|:-------------|--------------:|----------:|----------:|----------:|
| Water Sports | 19,838,886.94 | 27,084.00 | 21,808.00 |     39.20 |
| Camping      |  7,476,682.82 | 28,418.00 | 22,893.00 |     14.77 |
| Climbing     |  5,572,667.55 | 29,462.00 | 23,744.00 |     11.01 |
| Apparel      |  5,172,548.28 | 34,451.00 | 27,737.00 |     10.22 |
| Hiking       |  4,873,910.96 | 29,264.00 | 23,671.00 |      9.63 |
| Footwear     |  4,873,053.34 | 30,697.00 | 24,763.00 |      9.63 |
| Accessories  |  2,805,470.07 | 30,848.00 | 24,886.00 |      5.54 |


### Revenue by region (all years)

| Region   |       Revenue |    Orders |
|:---------|--------------:|----------:|
| Online   | 21,886,208.83 | 47,162.00 |
| West     |  9,223,765.26 | 19,901.00 |
| East     |  8,720,854.58 | 18,686.00 |
| Central  |  6,130,369.16 | 13,117.00 |
| Mountain |  4,652,022.13 |  9,829.00 |


### Revenue by channel and year

|   Year |       Online |        Store |   Online % |
|-------:|-------------:|-------------:|-----------:|
|   2022 | 2,958,204.37 | 5,249,416.59 |      36.04 |
|   2023 | 3,724,956.70 | 5,641,995.55 |      39.77 |
|   2024 | 4,538,679.80 | 5,927,167.14 |      43.37 |
|   2025 | 5,393,310.76 | 6,422,348.85 |      45.65 |
|   2026 | 5,271,057.20 | 5,486,083.00 |      49.00 |


### Revenue by year × category

|   Year |   Accessories |      Apparel |      Camping |     Climbing |     Footwear |       Hiking |   Water Sports |
|-------:|--------------:|-------------:|-------------:|-------------:|-------------:|-------------:|---------------:|
|   2022 |    461,713.59 |   885,457.89 | 1,274,521.48 |   897,693.20 |   806,291.58 |   781,034.05 |   3,100,909.17 |
|   2023 |    551,256.78 |   999,704.63 | 1,428,997.29 | 1,041,064.40 |   909,307.05 |   912,583.97 |   3,524,038.13 |
|   2024 |    602,224.04 | 1,106,918.26 | 1,543,795.22 | 1,184,058.99 | 1,025,479.32 | 1,025,668.62 |   3,977,702.49 |
|   2025 |    678,701.53 | 1,247,188.08 | 1,718,974.56 | 1,286,883.95 | 1,127,845.58 | 1,121,234.36 |   4,634,831.55 |
|   2026 |    511,574.13 |   933,279.42 | 1,510,394.27 | 1,162,967.01 | 1,004,129.81 | 1,033,389.96 |   4,601,405.60 |


### 2025 revenue by category

| Category     |      Revenue |
|:-------------|-------------:|
| Water Sports | 4,634,831.55 |
| Camping      | 1,718,974.56 |
| Climbing     | 1,286,883.95 |
| Apparel      | 1,247,188.08 |
| Footwear     | 1,127,845.58 |
| Hiking       | 1,121,234.36 |
| Accessories  |   678,701.53 |


### Top 10 products by revenue (all years)

|                                 |    Revenue |
|:--------------------------------|-----------:|
| (1166, 'Expedition Paddle 330') | 803,626.14 |
| (1189, 'Thermal Dry Bag 270')   | 760,446.93 |
| (1172, 'Storm Paddle 160')      | 751,826.08 |
| (1177, 'Summit PFD 410')        | 682,404.39 |
| (1151, 'Expedition Kayak 960')  | 662,568.73 |
| (1154, 'Expedition Kayak 220')  | 660,685.28 |
| (1186, 'Storm Dry Bag 630')     | 655,480.60 |
| (1148, 'Trail Kayak 330')       | 644,974.96 |
| (1178, 'Alpine PFD 270')        | 643,947.90 |
| (1153, 'Storm Kayak 710')       | 615,770.19 |


### Top 10 stores by revenue (all years)

|                                       |       Revenue |
|:--------------------------------------|--------------:|
| ('WEB', 'meridianoutfitters.com')     | 21,886,208.83 |
| ('S025', 'Meridian Grand Rapids')     |    823,480.17 |
| ('S015', 'Meridian Colorado Springs') |    811,368.66 |
| ('S016', 'Meridian Bozeman')          |    811,083.59 |
| ('S029', 'Meridian Boston')           |    802,016.83 |
| ('S031', 'Meridian Philadelphia')     |    799,340.73 |
| ('S026', 'Meridian Columbus')         |    786,872.32 |
| ('S011', 'Meridian Flagstaff')        |    784,552.54 |
| ('S033', 'Meridian Asheville')        |    782,548.38 |
| ('S006', 'Meridian Los Angeles')      |    782,301.61 |


### Bottom 5 stores by revenue (all years)

|                                 |    Revenue |
|:--------------------------------|-----------:|
| ('S038', 'Meridian Portland')   | 242,526.19 |
| ('S037', 'Meridian Burlington') | 413,917.02 |
| ('S039', 'Meridian Tampa')      | 417,733.66 |
| ('S032', 'Meridian Richmond')   | 680,520.18 |
| ('S024', 'Meridian Madison')    | 707,083.47 |


### Revenue by brand

| Brand         |       Revenue |
|:--------------|--------------:|
| Meridian      | 15,987,709.41 |
| NorthForge    |  7,770,625.62 |
| Summit Ridge  |  6,675,922.57 |
| Cascadia Gear |  5,383,729.93 |
| TrailWorks    |  4,702,297.92 |
| Granite Peak  |  3,866,329.75 |
| Blue Fjord    |  3,619,840.49 |
| Aurora        |  2,606,764.27 |


### Revenue by loyalty tier

| LoyaltyTier   |       Revenue |
|:--------------|--------------:|
| Bronze        | 15,328,297.61 |
| Silver        |  8,576,615.81 |
| Gold          |  3,973,658.49 |


### Revenue by customer segment

| Segment            |       Revenue |
|:-------------------|--------------:|
| Weekend Warrior    | 17,835,406.59 |
| Serious Enthusiast | 10,236,876.56 |
| Urban Casual       | 10,088,118.91 |
| Family Camper      | 10,055,234.10 |
| Professional Guide |  2,397,583.80 |


### Revenue by promo code

| PromoCode   |       Revenue |     Lines |
|:------------|--------------:|----------:|
| (none)      | 26,759,378.54 | 84,591.00 |
| BF25        |  4,080,750.16 | 16,905.00 |
| FALL10      |  5,033,168.95 | 17,262.00 |
| LOYAL5      |  5,160,483.19 | 16,939.00 |
| SPRING10    |  5,017,757.78 | 17,202.00 |
| SUMMER15    |  4,561,681.34 | 16,603.00 |


### Monthly revenue 2024 vs 2025 (for time-intelligence labs)

|   Month |         2024 |         2025 |   YoY % |
|--------:|-------------:|-------------:|--------:|
|       1 |   409,789.24 |   491,865.23 |   20.03 |
|       2 |   388,546.25 |   387,884.28 |   -0.17 |
|       3 |   565,525.10 |   661,355.77 |   16.95 |
|       4 |   761,119.05 |   850,077.66 |   11.69 |
|       5 | 1,005,221.48 | 1,188,574.38 |   18.24 |
|       6 | 1,373,751.16 | 1,341,938.21 |   -2.32 |
|       7 | 1,313,512.59 | 1,590,105.83 |   21.06 |
|       8 | 1,169,371.84 | 1,363,662.60 |   16.61 |
|       9 |   807,094.76 |   949,273.22 |   17.62 |
|      10 |   632,636.28 |   679,695.64 |    7.44 |
|      11 |   698,200.45 |   784,688.57 |   12.39 |
|      12 | 1,341,078.74 | 1,526,538.22 |   13.83 |


**Time-intelligence checkpoints:** 2025 YTD through 30 June = $4,921,695.53; same period 2024 = $4,503,952.28; YoY = 9.28%. Rolling 12 months ending 2026-10-31 = $13,068,366.99. Q4 2025 = $2,990,922.43. FY2026 (Oct 2025–Sep 2026) = $12,961,664.15.

**Ship date vs order date:** online revenue by ShipDate differs from OrderDate in every month; largest monthly difference = $46,059.26. Average WEB ship lag = 2.29 days.

## Level 2 facts


### Returns by category

| Category     |   Returns |    Refunds |     Lines |       Revenue |   Return rate % (returns / lines) |   Refund % of revenue |
|:-------------|----------:|-----------:|----------:|--------------:|----------------------------------:|----------------------:|
| Accessories  |  1,285.00 | 130,615.96 | 24,886.00 |  2,805,470.07 |                              5.16 |                  4.66 |
| Apparel      |  3,785.00 | 624,662.79 | 27,737.00 |  5,172,548.28 |                             13.65 |                 12.08 |
| Camping      |  1,112.00 | 328,594.28 | 22,893.00 |  7,476,682.82 |                              4.86 |                  4.39 |
| Climbing     |    714.00 | 153,559.85 | 23,744.00 |  5,572,667.55 |                              3.01 |                  2.76 |
| Footwear     |  3,836.00 | 668,830.25 | 24,763.00 |  4,873,053.34 |                             15.49 |                 13.73 |
| Hiking       |  1,369.00 | 252,531.22 | 23,671.00 |  4,873,910.96 |                              5.78 |                  5.18 |
| Water Sports |    836.00 | 669,341.16 | 21,808.00 | 19,838,886.94 |                              3.83 |                  3.37 |

Total returns = 12,937; total refunds = $2,828,135.51; overall return rate = 7.63% of order lines. Most common reason = Wrong size.


### Target vs actual by year (targets include Nov–Dec 2026 with no actuals)

|   Year |        Target |        Actual |   Attainment % |
|-------:|--------------:|--------------:|---------------:|
|   2022 |  9,437,682.00 |  8,207,620.96 |          86.97 |
|   2023 | 10,542,629.00 |  9,366,952.25 |          88.85 |
|   2024 | 11,456,056.00 | 10,465,846.94 |          91.36 |
|   2025 | 12,578,883.00 | 11,815,659.61 |          93.93 |
|   2026 | 13,252,487.00 | 10,757,140.20 |          81.17 |

**Inventory (semi-additive):** units on hand at 2026-10-31 = 134,219; at 2026-01-31 = 109,641; naive SUM over all snapshots = 9,892,629 (wrong, which is the point). WEB share of 2026-10-31 units = 42.3%.

**Employees:** 255 total; 5 regional managers; 39 store managers; deepest hierarchy depth = 5 (CEO → VP → Regional Manager → Store Manager → Associate).


### Regional managers (RLS test users)

| FullName        | Email                                      | Region   |
|:----------------|:-------------------------------------------|:---------|
| Catherine King  | catherine.king@meridianoutfitters.example  | West     |
| Kari Anderson   | kari.anderson@meridianoutfitters.example   | Mountain |
| Stacie Ross     | stacie.ross@meridianoutfitters.example     | Central  |
| Luis Brown      | luis.brown@meridianoutfitters.example      | East     |
| Benjamin Garcia | benjamin.garcia@meridianoutfitters.example | Online   |


## Level 3 facts


### Web sessions by device (ConvRate in %)

| Device   |   Sessions |   ConvRate |      Revenue |
|:---------|-----------:|-----------:|-------------:|
| Desktop  | 105,078.00 |       6.34 | 1,404,549.59 |
| Mobile   | 174,078.00 |       6.45 | 2,371,384.08 |
| Tablet   |  20,844.00 |       6.04 |   266,895.57 |


### Web sessions by channel

| Channel        |   Sessions |   ConvRate |
|:---------------|-----------:|-----------:|
| Direct         |  45,137.00 |       6.28 |
| Email          |  44,957.00 |       6.37 |
| Organic Search |  90,043.00 |       6.31 |
| Paid Search    |  60,144.00 |       6.41 |
| Referral       |  14,973.00 |       6.53 |
| Social         |  44,746.00 |       6.57 |

Total sessions = 300,000; identified (CustomerID present) = 126,000 (42.0%); overall conversion = 6.38%; attributed revenue = $4,042,829.24.

**Customer analytics:** customers with ≥2 orders = 20,959 (92.2% of buyers); average orders per buyer = 4.78; customers whose first order was in 2025 = 1,892. Average basket size (lines per order) = 1.56.

**ABC classification (by revenue):** A (top 70%) = 130 products; B (70–90%) = 96; C (rest) = 117.


## Values computed by Power BI Level 1 authors

All values below were computed by module authors with pandas over `shared-data/data/` using the same definitions as the top of this file (Revenue = SUM(LineTotal)). Each lab states its method beside the checkpoint.


These numbers are not in the generator's tables above but are quoted in Level 1 lab checkpoints and answer keys. They were computed with pandas over `data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv` and `customers.csv` (same method as the tables above: Revenue = SUM(LineTotal), Cost = SUM(LineCost), Orders = distinct OrderID) and re-verified during the Level 1 consistency pass. Reuse them rather than recomputing, and add new ones here when a module needs them.

### Power BI Files and shaping (Modules 2–4)

| Value | Number | Used in |
|---|---|---|
| Lines / revenue in `sales_monthly/sales_2026-10.csv` (October 2026) | 3,201 lines · $786,398.48 | L1 M02 stretch 2, M06 (FY2027 row) |
| Sales rows / Source.Name values / total if `sales_2026-10.csv` is duplicated in the folder | 172,703 · 59 · $51,399,618.44 | L1 M02 stretch 2 |
| Revenue in `sales_2024-07.csv` / `sales_2025-07.csv` | $1,313,512.59 / $1,590,105.83 | L1 M02 stretch 3, M08 |
| `products_export_raw.csv`: rows after skipping 2 junk rows | 361 (18 exact duplicates → 343) | L1 M03 |
| `products_export_raw.csv`: distinct Category spellings before / after Trim + Capitalize Each Word | 24 / 7 | L1 M03 |
| `products_export_raw.csv`: `N/A` in Unit Cost before / after dedup; `$`-prefixed List Price values; Product Names with stray spaces | 13 / 12 · 31 · 26 | L1 M03 |
| Products per category | Apparel 53 · Camping 49 · Water Sports 49 · Hiking 48 · Climbing 48 · Footwear 48 · Accessories 48 | L1 M03, M04 |
| `store_budget_2026_wide.csv` unpivoted rows / total 2026 budget | 480 (40 × 12) · 50,881,000 | L1 M03 |
| Sales[Discount] distinct values | 7 (0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30); min 0, max 0.3; LineTotal has 0 empties | L1 M03 |
| `customers_regional/` rows: west / central / east | 10,465 / 5,483 / 8,052 (= 24,000) | L1 M04 |
| Customers by LoyaltyTier | None 10,737 · Bronze 7,318 · Silver 4,073 · Gold 1,872 | L1 M04 |
| Order lines per store, lowest three (and the next) | S038 Portland ME 814 · S039 Tampa 1,345 · S037 Burlington 1,394 · (S024 Madison 2,252) | L1 M04 |
| Order lines for WEB | 73,590 | L1 M04 |
| Rows in `messy/sales_2024-07_legacy_format.csv`; combined rows if dropped into the folder | 3,593 · 173,095 | L1 M04 stretch 1 |
| Store opening dates, newest three | S037 Burlington 2024-06-02 · S039 Tampa 2024-07-19 · S038 Portland (ME) 2025-06-19 | L1 M04, M12 |
| State → Region mapping (from stores.csv; customers.csv agrees) | West: AZ CA ID NV OR UT WA · Mountain: CO MT NM WY · Central: IL MI MN MO OH TX WI · East: FL GA MA ME NC NY PA VA VT | L1 M04 note |
| Physical stores per region | West 12 · East 13 · Central 8 · Mountain 6 (+ WEB = Online) | L1 M12 |

### Power BI Date table (Module 6)

| Value | Number | Used in |
|---|---|---|
| Rows in a 2022-01-01 → 2026-12-31 date table; weekend days / weekdays | 1,826 · 522 / 1,304 | L1 M06 |
| October 2026 revenue by OrderDate vs by ShipDate | $786,398.48 vs $782,615.86 | L1 M06 stretch 3 |
| November 2026 revenue by ShipDate (October orders shipped in November) | $34,992.01 | L1 M06 stretch 3 |

### Power BI Measures (Module 7)

| Value | Number | Used in |
|---|---|---|
| Revenue per Customer (revenue ÷ 22,726 buyers) | $2,227.11 | L1 M07, M12 |
| Customers who never ordered | 1,274 (24,000 − 22,726) | L1 M07 |
| Gross Margin by year 2022→2026 | $3,769,197.89 · $4,302,144.84 · $4,815,626.61 · $5,445,304.14 · $4,960,504.58 | L1 M07 |
| Average Order Value by year 2022→2026 | $457.58 · $457.66 · $457.82 · $463.63 · $490.16 | L1 M07 |
| Margin % by category | Climbing 46.99 · Water Sports 46.51 · Accessories 45.93 · Footwear 45.89 · Apparel 45.73 · Hiking 45.43 · Camping 44.71 | L1 M07, M12 |
| Average Unit Price (revenue ÷ units) | $240.76 (AVERAGE(UnitPrice) is $259.42, a different thing) | L1 M07 stretch, M12 |
| Discount Amount = SUMX(Quantity × UnitPrice × Discount) | $3,982,066.65 | L1 M07 stretch, M12 |
| Gross list value SUMX(Quantity × UnitPrice); gross − net revenue | $54,595,408.07; $3,982,188.11 (differs from Discount Amount by $121.46 because each LineTotal is rounded to the cent) | L1 M07 stretch, M12 |
| Discount % of gross list value | 7.29% | L1 M07 stretch, M12 |

### Power BI Visuals, interactivity and design (Modules 8–10)

| Value | Number | Used in |
|---|---|---|
| Brand share of revenue | Meridian 31.59% · NorthForge 15.35% · Summit Ridge 13.19% · Cascadia Gear 10.64% · TrailWorks 9.29% · Granite Peak 7.64% · Blue Fjord 7.15% · Aurora 5.15% | L1 M08, M12 |
| Meridian Denver (S013): revenue · orders · Water Sports revenue | $781,737.50 · 1,650 · $309,397.54 | L1 M08, M09 |
| Meridian Denver (S013), 2025 only: revenue · orders | $182,726.87 · 374 | L1 M09 |
| Expedition Paddle 330 (ProductID 1166): units · Margin % | 569 · 50.87% | L1 M09 |
| 2025 revenue by region | Online $5,393,310.76 · East $2,103,619.50 · West $1,985,814.16 · Central $1,329,703.38 · Mountain $1,003,211.81 | L1 M09 stretch |
| Meridian Grand Rapids (S025): orders | 1,758 | L1 M12 |
| Online share of revenue, all years | 43.24% (card shows 43.2% at 1 dp) | L1 M10, M12 |
| Grand Rapids ÷ Los Angeles revenue ratio | 1.05 ($823,480.17 / $782,301.61) | L1 M10 |
| Text contrast `#333333` on white | ≈ 12.6:1 | L1 M10 |

### Power BI Capstone (Module 12)

| Value | Number | Used in |
|---|---|---|
| Revenue per Store, all 40 stores / physical stores only (39) | $1,265,330.50 / $736,590.03 (physical revenue $28,727,011.13) | L1 M12 |
| Revenue per physical store by year (stores with sales) | 2022 $145,817.13 (36) · 2023 $156,722.10 (36) · 2024 $155,978.08 (38) · 2025 $164,675.61 (39) · 2026 $140,668.79 (39) | L1 M12 |
| Revenue per physical store by region | Mountain $775,337.02 (6) · West $768,647.10 (12) · Central $766,296.14 (8) · East $670,834.97 (13) | L1 M12 |
| Average Units per Order; Water Sports only | 1.93 (1.9341); 1.34 | L1 M12 |
| House brand (Meridian) share / Margin % vs other brands | 31.59% / 45.08% vs 46.45% | L1 M12 |
| Store Revenue % (1 − online share) | 56.76% | L1 M12 |
| Water Sports revenue per unit | $732.49 | L1 M12 |
| Camping + Climbing + Apparel share of revenue | 36.00% | L1 M12 |
| Mature-store revenue range (36 stores opened before 2024) | $680,520.18 (Richmond) to $823,480.17 (Grand Rapids) | L1 M12 |
| Highest-earning physical store in 2025 | Tampa (S039) $197,521.51 | L1 M12 |
| January–October 2025 revenue (like-for-like with 2026) | $9,504,432.82 | L1 M12 |
| Order lines with a promo code | 50.09% | L1 M12 |
| Weekend share of revenue vs weekend share of days | 35.26% vs 28.59% | L1 M12 |
| Segment share: Weekend Warrior / Professional Guide | 35.24% / 4.74% | L1 M12 |
| WEB revenue ÷ best physical store | 26.6× | L1 M12 |


## Values computed by Power BI Level 2 authors

All values below were computed by module authors with pandas over `shared-data/data/` using the same definitions as the top of this file (Revenue = SUM(LineTotal)). Each lab states its method beside the checkpoint.

### Power BI Level 2 capstone (Module 12)

Computed with pandas over `L1-core/sales_all.csv` + `L2-analyst/returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, joined to `products.csv` / `stores.csv` / `customers.csv`. Refunds are dated by ReturnDate; Net Revenue = Revenue − Refunds; Return Rate = returns ÷ order lines; "to date" targets = target months ≤ 2026-10-31; closing balance = snapshot on the last date in context with inventory rows.

| Value | Number | Used in |
|---|---|---|
| Net Revenue (all years) · Refund % of revenue · Net Margin % ((Rev − Cost − Refunds) ÷ Rev) | $47,785,084.45 · 5.59% · 40.43% | L2 M12 |
| Refunds by return year 2022→2026 | $454,291.29 · $538,377.38 · $601,624.34 · $635,939.99 · $597,902.51 | L2 M12 |
| Returns by return year 2022→2026 (return rate %) | 1,991 (7.13) · 2,466 (7.72) · 2,758 (7.71) · 2,982 (7.51) · 2,740 (8.01) | L2 M12 |
| Refunds by order year 2025 (if Returns is filtered through Sales[OrderDate] instead of ReturnDate) | $638,798.82 | L2 M12 |
| Net Margin % by category | Climbing 44.24 · Water Sports 43.13 · Accessories 41.27 · Camping 40.31 · Hiking 40.25 · Apparel 33.66 · Footwear 32.16 | L2 M12 |
| Return reasons (count) | Wrong size 4,499 (34.78%) · Changed mind 2,589 · Defective 2,587 · Not as described 1,529 · Arrived late 1,066 · Duplicate order 667 | L2 M12 |
| Returns by condition (count · refunds) | Resellable 7,743 · $1,702,057.42 · Open Box 3,250 · $699,695.60 · Damaged 1,944 · $426,382.49 | L2 M12 |
| Return rate online vs store | 7.60% vs 7.65% | L2 M12 |
| Refunds by region | Online $1,227,823.15 · West $522,219.79 · East $483,101.37 · Central $346,934.25 · Mountain $248,056.95 | L2 M12 |
| Net Revenue by region | Online $20,658,385.68 · West $8,701,545.47 · East $8,237,753.21 · Central $5,783,434.91 · Mountain $4,403,965.18 | L2 M12 |
| Target Revenue, all 60 months · to date (Jan 2022–Oct 2026) | $57,267,737.00 · $55,455,937.00 | L2 M12 |
| Attainment %, all years naive · to date | 88.38% · 91.27% | L2 M12 |
| 2026 target Jan–Oct · attainment to date | $11,440,687.00 · 94.03% | L2 M12 |
| 2026 attainment by month Jan→Oct | 88.46 · 89.06 · 94.22 · 98.18 · 96.93 · 91.95 · 93.79 · 95.20 · 93.23 · 95.49 | L2 M12 |
| 2025 attainment by region | Online 96.54 · West 93.65 · Central 93.10 · Mountain 92.69 · East 89.10 | L2 M12 |
| 2025 attainment by category | Apparel 94.90 · Hiking 94.58 · Water Sports 94.18 · Footwear 93.93 · Climbing 93.35 · Accessories 93.31 · Camping 92.85 | L2 M12 |
| 2025 store attainment: best three · worst (stores reaching 100%: none) | Salt Lake City 97.53 · Minneapolis 97.04 · San Diego 96.92 · Portland ME (S038) 54.17 ($100,981.11 vs $186,416 target) | L2 M12 |
| 2026 attainment to date by region | Online 95.03 · Central 93.16 · West 93.14 · East 93.08 · Mountain 92.86 | L2 M12 |
| FY revenue (Oct–Sep) FY2022 (9 months)→FY2027 (Oct 2026 only) | $6,080,399.80 · $9,087,823.08 · $10,200,281.80 · $11,496,652.65 · $12,961,664.15 · $786,398.48 | L2 M12 |
| FY2026 growth vs FY2025 | 12.74% | L2 M12 |
| FY YTD at 2026-06-30 (Oct 2025–Jun 2026) · same period FY2025 | $8,664,314.23 · $7,593,611.00 | L2 M12 |
| Rolling 12 months ending 2025-10-31 | $11,543,712.01 | L2 M12 |
| Like-for-like YoY 2026 (Jan–Oct 2026 vs Jan–Oct 2025) | 13.18% | L2 M12 |
| Units on hand closing balance: 2024-12-31 · 2025-12-31 · 2025-10-31 | 100,080 · 100,816 · 134,322 | L2 M12 |
| Units on hand by month-end 2026 Jan→Oct | 109,641 · 134,232 · 169,210 · 202,053 · 226,651 · 236,141 · 227,086 · 202,128 · 169,301 · 134,219 | L2 M12 |
| Units on hand 2026-10-31 by region | Online 56,838 · East 25,585 · West 23,813 · Central 15,990 · Mountain 11,993 | L2 M12 |
| Units on hand 2026-10-31 by category | Apparel 20,749 · Hiking 20,640 · Footwear 19,421 · Accessories 19,121 · Camping 18,254 · Climbing 18,112 · Water Sports 17,922 | L2 M12 |
| Inventory value at cost 2026-10-31 (Σ UnitsOnHand × Products.UnitCost) | $17,816,788.44 | L2 M12 |
| Store-product lines below reorder point at 2026-10-31 (of 2,540) · at or below | 69 (West 26 · Central 20 · East 15 · Mountain 8 · Online 0) · 90 | L2 M12 |
| Water Sports share of revenue 2025 · 2026 | 39.23% · 42.78% | L2 M12 |
| Average Order Value online vs store | $464.06 vs $466.86 | L2 M12 |
| Online share of revenue 2026 by month Jan→Oct | 49.08 · 49.09 · 48.92 · 50.56 · 48.30 · 47.42 · 47.38 · 49.96 · 52.22 · 48.38 | L2 M12 |
| Promo-code share of revenue (all years · 2025 · 2026) | 47.13% · 46.90% · 46.96% | L2 M12 |
| Discount Amount (SUMX) on promo lines only | $3,553,646.36 | L2 M12 |
| By promo code: Margin % · AOV · return rate % | (none) 49.16 · $493.55 · 7.70; BF25 33.16 · $377.29 · 7.37; FALL10 44.51 · $457.06 · 7.38; LOYAL5 47.34 · $473.83 · 7.67; SPRING10 44.26 · $458.16 · 7.81; SUMMER15 41.20 · $422.14 · 7.60 | L2 M12 |
| Units per order line, every promo code | 1.24 | L2 M12 |
| Buyers by year 2022→2026 (new customers = first order in that year) | 11,410 (11,410) · 12,624 (5,288) · 13,889 (2,853) · 15,233 (1,892) · 14,276 (1,283) | L2 M12 |
| 2025 returning customers · revenue from new · from returning | 13,341 · $1,448,347.65 (12.26%) · $10,367,311.96 | L2 M12 |
| Projected Revenue = Σ Qty × UnitPrice × (1 − d): d = 0 · 0.07 · 0.10 · 0.30 | $54,595,408.07 · $50,773,729.51 · $49,135,867.26 · $38,216,785.65 | L2 M12 |
| Calculation-group check, Year 2025: Net Revenue PY · YoY; Units Sold PY · YoY; Units On Hand PY · YoY | $9,864,222.60 · 13.3%; 44,211 · 11.6%; 100,080 · 0.7% | L2 M12 |
| Stores sharing a name | Meridian Portland: S002 (OR, West) and S038 (ME, East) — rank by StoreID | L2 M12 |


These numbers are quoted in Power BI Level 2 lab checkpoints, answer keys and the capstone walkthrough but are not in the generator's tables or the appendices above (values already listed there, such as Discount Amount, the gross list value, AOV by year, January–October 2025 revenue, orders over $1,000 and their revenue, the largest order, the line-weighted AOV, the promo-line share and the first-order-year counts, are not repeated). Method unless stated: pandas over `data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv` and `customers.csv` on ProductID / StoreID / CustomerID, and over `data/L2-analyst/returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv` and `employees.csv`; Revenue = SUM(LineTotal), Cost = SUM(LineCost), Orders = distinct OrderID, Refunds = SUM(RefundAmount) by ReturnDate. Every value was re-verified during the Level 2 consistency pass.

### Power BI Modeling and returns (Modules 1, 10, 12)

| Value | Number | Used in |
|---|---|---|
| Net Revenue (revenue − refunds) | $47,785,084.45 | L2 M11, M12 |
| Refund % of revenue / Net Margin % ((revenue − cost − refunds) ÷ revenue) | 5.59% / 40.43% | L2 M12 |
| Returns by ReturnDate year 2022→2026 (count; rate vs order lines of that year) | 1,991 (7.13%) · 2,466 (7.72%) · 2,758 (7.71%) · 2,982 (7.51%) · 2,740 (8.01%) | L2 M01, M12 |
| Refunds by ReturnDate year 2022→2026 | $454,291.29 · $538,377.38 · $601,624.34 · $635,939.99 · $597,902.51 | L2 M12 |
| Return rate per *order* (the wrong denominator) | 11.90% | L2 M12 |
| Net Margin % by category | Climbing 44.24 · Water Sports 43.13 · Accessories 41.27 · Camping 40.31 · Hiking 40.25 · Apparel 33.66 · Footwear 32.16 | L2 M12 |
| Return reasons | Wrong size 4,499 (34.78%) · Changed mind 2,589 · Defective 2,587 · Not as described 1,529 · Arrived late 1,066 · Duplicate order 667 | L2 M12 |
| Returns by condition (count · refunds) | Resellable 7,743 · $1,702,057.42; Open Box 3,250 · $699,695.60; Damaged 1,944 · $426,382.49 | L2 M12 |
| Return rate online vs store lines | 7.60% vs 7.65% | L2 M08, M12 |
| Returns and sales lines for Expedition Paddle 330 (ProductID 1166) | 13 returns · 455 lines | L2 M01 stretch |
| Employees with no StoreID (the (Blank) store) / employees per store | 7 / 4 to 9 | L2 M01 |
| Employees per hierarchy level 1→5 / longest `Path` | 1 · 1 · 5 · 40 · 208 / 29 characters | L2 M01 |
| West region: targets · returns · units on hand 2026-10-31 | $10,267,178 · 2,356 · 23,813 | L2 M10 |
| Store S001 (Meridian Seattle, Heidi Lee): revenue · lines · orders · targets · returns · refunds | $772,687.47 · 2,572 · 1,641 · $861,443 · 191 · $40,917.62 | L2 M10, M12 |
| Mountain + Central revenue (two-region security row) | $10,782,391.29 | L2 M10 stretch |
| Net Revenue by region: Online · West · East · Central · Mountain | $20,658,385.68 · $8,701,545.47 · $8,237,753.21 · $5,783,434.91 · $4,403,965.18 | L2 M12 |

### Power BI Targets (Modules 1, 4, 8, 12)

| Value | Number | Used in |
|---|---|---|
| Total target (Jan 2022–Dec 2026) / overall attainment | $57,267,737 / 88.38% | L2 M01, M04, M12 |
| Targets January–October 2026 / 2026 attainment to date | $11,440,687 / 94.03% | L2 M01, M12 |
| Targets to 2026-10-31 (all years) / attainment to date | $55,455,937 / 91.27% | L2 M12 |
| Targets by category (attainment %) | Water Sports $22,656,032 (87.57) · Camping $8,439,453 (88.59) · Climbing $6,288,292 (88.62) · Apparel $5,756,404 (89.86) · Hiking $5,488,731 (88.80) · Footwear $5,480,534 (88.92) · Accessories $3,158,291 (88.83) | L2 M01, M04 |
| Physical-store targets / stores-only attainment, all years | $33,595,199 / 85.51% | L2 M04 |
| Stores-only attainment by year 2022→2026 | 83.16 · 85.04 · 88.28 · 91.85 · 79.03% | L2 M04 |
| 2025 attainment by store: ≥100% / 90–100% / <90% | 0 / 35 / 5 (S038 54.17 · S029 87.29 · S039 88.89 · S022 89.11 · S023 89.42); best S010 Salt Lake City 97.53% | L2 M08, M12 |
| 2025 attainment by region | Online 96.54 · West 93.65 · Central 93.10 · Mountain 92.69 · East 89.10% | L2 M12 |

### Power BI Evaluation context, CALCULATE and iterators (Modules 3–5, 9)

| Value | Number | Used in |
|---|---|---|
| Camping order lines in 2025 | 5,277 | L2 M03 |
| Average revenue per line (revenue ÷ 169,502) | $298.60 | L2 M03, M12 |
| Average product revenue (revenue ÷ 343; every product has sales) / SUMX of per-product revenue without context transition | $147,560.41 / $17,360,334,446.28 (343 × total) | L2 M03, M05 |
| Revenue per order by category (orders containing the category) | Water Sports 984.12 · Camping 348.92 · Climbing 252.08 · Hiking 220.30 · Footwear 211.09 · Apparel 203.38 · Accessories 121.33 | L2 M03, M05 stretch |
| Subcategory share of its category: Kayaks ÷ Water Sports; Sleeping Bags ÷ Camping | $4,903,817.80 → 24.72%; $1,664,000.88 → 22.26% | L2 M04 |
| Visual-total shares with Camping, Hiking, Climbing selected (sum $17,923,261.33) | Camping 41.71 · Climbing 31.09 · Hiking 27.19% | L2 M04 |
| Region share of physical-store revenue ($28,727,011.13) / of all revenue | West 32.11 / 18.22 · East 30.36 / 17.23 · Central 21.34 / 12.11 · Mountain 16.19 / 9.19% | L2 M04 stretch |
| Top store per region (all years) | Central Grand Rapids $823,480.17 · Mountain Colorado Springs $811,368.66 · East Boston $802,016.83 · West Flagstaff $784,552.54 | L2 M04 |
| Top 5 / Top 10 / Top 20 products revenue; top-10 share | $3,660,872.27 / $6,881,731.20 / $12,040,102.87; 13.60% | L2 M04 |
| WEB September 2026 revenue by OrderDate / by ShipDate / difference | $601,959.21 / $648,018.47 / $46,059.26 | L2 M04 |
| Median order value / average lines per order (4 dp) | $294.98 / 1.5594 | L2 M05 |
| Discount Amount by year 2022→2026 | $658,845.00 · $748,543.15 · $818,369.01 · $922,864.11 · $833,445.38 | L2 M05 |
| Weighted average discount (Σ discount × qty × price ÷ Σ qty × price) vs simple AVERAGE(Discount); 2022 only | 7.2938% vs 7.2868%; 7.43% vs 7.33% | L2 M05 |
| Meridian Portland ME (S038): products ever sold; average product revenue (÷ 308) vs ÷ 343 | 308; $787.42 vs $707.07 | L2 M05 |
| Revenue from discounted lines; discounted / undiscounted line counts | $25,574,280.16; 91,627 / 77,875 | L2 M05 stretch, M09 |
| Physical-store square footage; revenue per sq ft overall; by region; Seattle (S001) | 429,554; $66.88; Central 110.77 · Mountain 95.42 · West 56.91 · East 53.38; $150.30 | L2 M05 stretch |
| Average order value online vs store | $464.06 vs $466.86 | L2 M12 |
| Column cardinalities: Sales[OrderLineID] · Sales[OrderID] · Customers[Email] · Customers[City] · Sales[LineTotal] · Sales[Discount] | 169,502 · 108,695 · 23,999 · 15,185 · 1,997 · 7 | L2 M02, M09 |
| Aggregation table rows: Month × Store × Category / Date × Store × Category | 15,269 / 91,366 | L2 M09 stretch |

### Power BI Power Query (Module 2)

| Value | Number | Used in |
|---|---|---|
| Distinct product names (343 rows) / names containing "PFD" | 341 / 9 | L2 M02 |
| Combined rows with `sales_2024-07_legacy_format.csv` (3,593 rows) in the folder; July 2024 lines after normalising; total revenue | 173,095; 7,186; $51,926,732.55 | L2 M02 |
| Sales rows with a 2025-only RangeStart/RangeEnd window | 39,694 | L2 M02 |
| Customers who joined in 2026 (JoinDate 2012-01-01 to 2026-10-30) | 1,345 | L2 M02 |

### Power BI Time intelligence and inventory (Modules 6, 7, 8, 12)

| Value | Number | Used in |
|---|---|---|
| September 2026 revenue; October 2026 month-over-month | $1,152,825.72; −31.79% | L2 M06 |
| Fiscal YTD at March 2026 (Oct 2025–Mar 2026) / at June 2026 / same period FY2025 | $4,820,112.81 / $8,664,314.23 / $7,593,611.00 | L2 M06, M12 |
| Fiscal years FY2022 (9 months) → FY2027 (Oct 2026 only) | $6,080,399.80 · $9,087,823.08 · $10,200,281.80 · $11,496,652.65 · $12,961,664.15 · $786,398.48 | L2 M12 |
| QTD at November 2025; MTD 1–15 October 2026 | $1,464,384.21; $378,240.93 | L2 M06 |
| Rolling 12 months at June 2026 / at October 2025 | $12,567,355.88 / $11,543,712.01 | L2 M06, M12 |
| Average monthly revenue: all 58 months / 2025 / 2026 | $872,641.72 / $984,638.30 / $1,075,714.02 | L2 M06 |
| Revenue 2025-01-02 to 2025-11-01 (364-day shift) | $9,515,393.19 (13.05% growth) | L2 M06 stretch |
| Like-for-like 2026 growth (Jan–Oct 2026 vs Jan–Oct 2025) | 13.18% | L2 M06, M12 |
| July 2025: share of 2025 revenue; month-over-month; 3-month moving average at December 2025 | 13.46%; 18.49%; $996,974.14 | L2 M08 |
| Units Sold 2025 vs 2024 YoY; Margin % 2025 vs 2024 relative change | 11.6% (49,357 vs 44,211); 0.2% (46.09 vs 46.01) | L2 M07 |
| Projected revenue at a flat discount of 0% / 7% / 10% / 30%; 10% delta vs actual | $54,595,408.07 / $50,773,729.51 / $49,135,867.26 / $38,216,785.65; −$1,477,352.70 | L2 M07, M12 |
| West + East revenue (TREATAS selection) | $17,944,619.84 | L2 M07 |
| Units on hand at 2025-12-31 / 2025-10-31 / 2026-06-30 (peak) | 100,816 / 134,322 / 236,141 | L2 M06, M12 |
| Naive SUM of snapshots by year 2025 / 2026 | 2,020,716 / 1,810,662 | L2 M01, M06 |
| Units on hand 2026-10-31 by region | Online 56,838 · East 25,585 · West 23,813 · Central 15,990 · Mountain 11,993 | L2 M06, M12 |
| Units on hand 2026-10-31 by category | Apparel 20,749 · Hiking 20,640 · Footwear 19,421 · Accessories 19,121 · Camping 18,254 · Climbing 18,112 · Water Sports 17,922 | L2 M12 |
| Inventory value at cost 2026-10-31 (Σ UnitsOnHand × UnitCost) | $17,816,788.44 | L2 M12 |
| Store-product lines below / at-or-below reorder point at 2026-10-31 (of 2,540) | 69 (West 26 · Central 20 · East 15 · Mountain 8 · Online 0) / 90 | L2 M12 |

### Power BI Analytics page and customers (Modules 8, 12)

| Value | Number | Used in |
|---|---|---|
| Decomposition path by High value: Online → meridianoutfitters.com → Water Sports → Meridian brand | $21,886,208.83 → $21,886,208.83 → $8,479,866.43 → $2,588,861.44 | L2 M08 |
| 2025 units per physical store (min–max) | 433–797 | L2 M08 |
| Online share by month, 2026 | Jan 49.08 · Feb 49.09 · Mar 48.92 · Apr 50.56 · May 48.30 · Jun 47.42 · Jul 47.38 · Aug 49.96 · Sep 52.22 · Oct 48.38% | L2 M12 |
| Revenue from promo-code lines as share of revenue; discount through promo codes | 47.13%; $3,553,646.36 | L2 M12 |
| Buyers in 2025 / new in 2025 / returning; buyers in 2026 | 15,233 / 1,892 / 13,341; 14,276 | L2 M12 |
| Top physical stores 2025 | Tampa (S039) $197,521.51 · Grand Rapids (S025) $193,156.01 · Asheville (S033) $192,010.23 | L2 M12 |


## Values computed by Power BI Level 3 authors

All values below were computed by module authors with pandas over `shared-data/data/` using the same definitions as the top of this file (Revenue = SUM(LineTotal)). Each lab states its method beside the checkpoint.

### Power BI Level 3, Module 2: Fabric lakehouse and Direct Lake (computed by the module author)

Method: pandas over `sales_all.csv` and `dates.csv`; fiscal year = calendar year + 1 when month ≥ 10 (same rule as `dates.csv`).

| Value | Number | Used in |
|---|---|---|
| Revenue by fiscal year FY2022→FY2027 (FY2022 = Jan–Sep 2022 only; FY2027 = Oct 2026 only) | $6,080,399.80 · $9,087,823.08 · $10,200,281.80 · $11,496,652.65 · $12,961,664.15 · $786,398.48 | L3 M02 checkpoint C |
| Order lines by fiscal year FY2022→FY2027 | 19,055 · 30,732 · 34,665 · 38,310 · 43,539 · 3,201 | L3 M02 |
| Rows per FiscalYear in a 2022-01-01 → 2026-12-31 date table | FY2022 273 · FY2023 365 · FY2024 366 · FY2025 365 · FY2026 365 · FY2027 92 | L3 M02 |
| Products by Status | Active 314 · Discontinued 29 | L3 M02 |
| Revenue and rows after inserting a second copy of order line SO-100001-1 (LineTotal $89.24) | $50,613,309.20 · 169,503 | L3 M02 stretch 2 |

### Power BI Level 3, Module 4: advanced DAX patterns (computed by the module author)

Method: pandas over `L1-core/sales_all.csv` joined to `products.csv`, `stores.csv`, `customers.csv`, `L2-analyst/employees.csv`, `stores_with_managers.csv` and `L3-enterprise/exchange_rates.csv`, reproduced by `powerbi/level-3/module-04-advanced-dax-patterns/snippets/expected_values.py`. Cohort month = calendar month of a customer's MIN(OrderDate); months since = whole calendar months; ABC = cumulative revenue share ≤ 0.70 → A, ≤ 0.90 → B; price bands on `Sales[UnitPrice]`, lower bound inclusive, upper exclusive; basket companions = distinct OrderIDs containing both ProductIDs; daily currency conversion = Σ over days of (day revenue × that day's USD→X rate), average-rate = year revenue × mean of the year's daily rates; open orders on day d = order lines with OrderDate ≤ d and ShipDate > d. Values also used by the Level 3 capstone are repeated in its section below.

| Value | Number | Used in |
|---|---|---|
| Jan 2024 cohort (164 customers): retained at months 1 · 3 · 6 · 12 and retention % | 9 (5.49%) · 15 (9.15%) · 17 (10.37%) · 7 (4.27%) | L3 M04 checkpoint A |
| Dynamic ABC: A products at threshold 0.60 · 0.70 · 0.80 (all years); at A = 0.70 / B = 0.80 | 96 · 130 · 171; A 130 / B 41 / C 172 | L3 M04 checkpoint B2, stretch 3 |
| Pareto curve: rank 1 product · top 10 products' revenue and share | Expedition Paddle 330 $803,626.14 · $6,881,731.20 = 13.60% | L3 M04 checkpoint B3 |
| Price bands (<$50 · $50–150 · $150–500 · $500+): lines / revenue, all years | 19,217 / $813,938.62 · 52,156 / $6,241,532.23 · 80,341 / $24,760,986.62 · 17,788 / $18,796,762.49 (totals 169,502 / $50,613,219.96) | L3 M04 checkpoint C |
| Price bands, 2025 revenue | $196,350.21 · $1,481,743.62 · $5,713,516.64 · $4,424,049.14 (total $11,815,659.61) | L3 M04 checkpoint C |
| `Sales[UnitPrice]` distinct values | 126 | L3 M04 Part C |
| Basket: orders containing Expedition Kayak 960 (revenue $662,568.73); top companions; distinct companion products | 433; Ultralight Paddle 510 = 6, then Alpine PFD 270 · Classic Dry Bag 600 · Classic Sandal 440 · Summit Winter Boot 760 = 5; 244 | L3 M04 checkpoint D |
| `exchange_rates.csv` rows (5 currencies × 1,765 days, 2022-01-01 → 2026-10-31) | 8,825 | L3 M04 Part E |
| 2025 revenue, daily vs average rate: EUR · GBP · CAD (difference) | €11,309,440.71 vs €11,276,473.83 (+€32,966.87, +0.29%; mean 2025 rate 0.954367) · £10,097,207.28 vs £10,074,516.96 (+£22,690.32) · C$15,101,308.74 vs C$15,116,453.14 (−C$15,144.40) | L3 M04 checkpoint E |
| Employees depth distribution (depth 1→5); `Stores[Manager Path]` for WEB | 1 · 1 · 5 · 40 · 208; `E0001|E0002|E0007|E0248` | L3 M04 Part F |
| Revenue by Manager: Heidi Lee (S001) · Alyssa Melendez (WEB) | $772,687.47 · $21,886,208.83 (regional managers = revenue by region) | L3 M04 checkpoint F |
| Open WEB orders: peak day · lines / distinct orders; 2025-07-15; mean open lines per day 2022–2026; WEB lines shipping same day | 2025-12-07 · 353 / 207; 132 / 87; 95.4; 7,265 of 73,590 | L3 M04 checkpoint G |
| New / returning / lost customers (stretch): 2025 Active · New · Returning · Lost · Lost vs prior year; 2026 (Jan–Oct) | 15,233 · 1,892 · 13,341 · 6,210 · 4,341; 14,276 · 1,283 · 12,993 · 8,450 · 5,928 | L3 M04 stretch 1 |
| Period selector (stretch), Year = 2025: selected · previous year · rolling 12 months · fiscal YTD (Oct–Dec 2025) | $11,815,659.61 · $10,465,846.94 · $11,815,659.61 · $2,990,922.43 | L3 M04 stretch 2 |

### Power BI Level 3, Module 3: incremental refresh and store events (computed by the module author)

| Value | Number | Used in |
|---|---|---|
| October 2026 orders shipped in November (max `ShipDate` 2026-11-07) | 143 lines ($34,992.01 by ShipDate, see Level 1 Module 6) | L3 M03 stretch 2 |
| `snippets/api_sim/page_*.json` store events: rows · null `Attendees` (page 4) · SUM Attendees · SUM Cost · most frequent EventType | 100 · 20 · 5,431 · $147,455.11 · Trail Cleanup (20) | L3 M03 checkpoint D |
| Partition names after a November 2026 refresh (Year / YearQn / YearQnMM scheme) | `2021` (empty) · `2022`–`2025` · `2026Q1`–`2026Q3` · `2026Q410` · `2026Q411` (empty) | L3 M03, M07, M10 |

### Power BI Level 3, Module 9: Copilot and AI (computed by the module author)

Method: pandas over `sales_all.csv`, `products.csv`, `stores.csv`, `returns.csv`. Revenue = SUM(LineTotal); first-order year = year of a customer's minimum OrderDate; cohort retention = distinct customers of the cohort who ordered in the year ÷ cohort size; returns dated by ReturnDate, order lines by OrderDate; ABC by cumulative share of all-years product revenue.

| Value | Number | Used in |
|---|---|---|
| 2025 revenue share by category | Water Sports 39.23 · Camping 14.55 · Climbing 10.89 · Apparel 10.56 · Footwear 9.55 · Hiking 9.49 · Accessories 5.74 | L3 M09 checkpoint B |
| Flawed "YoY" divided by all-years revenue (planted error) 2025 / 2024 | 2.67% / 2.17% (correct: 12.90% / 11.73%) | L3 M09 Part B |
| Distinct customers by order year 2022→2026 (what a wrong cohort measure returns) | 11,410 · 12,624 · 13,889 · 15,233 · 14,276 (correct cohort sizes: 11,410 · 5,288 · 2,853 · 1,892 · 1,283) | L3 M09 Part B |
| Cohort retention by first-order year: customers active in each year | 2022 cohort: 11,410 · 7,336 · 7,525 · 7,783 · 6,893 (2022→2026) · 2023 cohort: 5,288 · 3,511 · 3,600 · 3,225 · 2024 cohort: 2,853 · 1,958 · 1,734 · 2025 cohort: 1,892 · 1,141 | L3 M09 checkpoint B |
| Cohort retention % (same matrix) | 2022 cohort 64.29 · 65.95 · 68.21 · 60.41 · 2023 cohort 66.40 · 68.08 · 60.99 · 2024 cohort 68.63 · 60.78 · 2025 cohort in 2026 60.31 | L3 M09 checkpoint B |
| ABC with wrong 80/95 thresholds (planted error) | A 171 · B 95 · C 77 (correct 70/90: 130 · 96 · 117) | L3 M09 Part B |
| Returns by reason (count, share, refunds) | Wrong size 4,499 (34.78%, $973,388.42) · Changed mind 2,589 (20.01%, $580,124.04) · Defective 2,587 (20.00%, $556,231.24) · Not as described 1,529 (11.82%, $333,047.30) · Arrived late 1,066 (8.24%, $247,436.07) · Duplicate order 667 (5.16%, $137,908.44) | L3 M09 checkpoints C, E |
| Returns by condition | Resellable 7,743 (59.85%) · Open Box 3,250 · Damaged 1,944 | L3 M09 Part B |
| Average refund per return | $218.61 | L3 M09 Part B |
| Returns and refunds by ReturnDate year 2022→2026 | 1,991 / $454,291.29 · 2,466 / $538,377.38 · 2,758 / $601,624.34 · 2,982 / $635,939.99 · 2,740 / $597,902.51 | L3 M09 Part C |
| 2025 return rate (2025 returns ÷ 2025 order lines) | 7.51% (2,982 ÷ 39,694); by category: Footwear 15.02 · Apparel 13.88 · Hiking 5.49 · Accessories 5.36 · Camping 4.36 · Water Sports 3.55 · Climbing 2.97 | L3 M09 checkpoint C |
| Returns YoY 2025 vs 2024 | +8.12% | L3 M09 Part C |
| Water Sports 2025 YoY | +16.52% (4,634,831.55 vs 3,977,702.49) | L3 M09 Part D |
| `complaints.csv` (synthetic, 50 rows) known-reason counts | Wrong size 17 · Changed mind 10 · Defective 10 · Not as described 6 · Arrived late 4 · Duplicate order 3 | L3 M09 Part E |

### Power BI Paginated reports (Level 3 Module 6)

Computed with pandas over `L1-core/sales_all.csv` joined to `products.csv` (Revenue = SUM(LineTotal), Cost = SUM(LineCost) by Category, OrderDate in December 2025) and `L2-analyst/targets_monthly.csv` (TargetRevenue for the store, Year 2025, Month 12); Attainment = Revenue ÷ Target.

| Value | Number | Used in |
|---|---|---|
| Seattle (S001), Dec 2025, by category: Revenue · Cost · Target · Attainment | Accessories 1,605.55 · 860.05 · 1,806 · 88.90% ; Apparel 4,778.76 · 2,449.32 · 4,429 · 107.90% ; Camping 3,041.86 · 1,614.57 · 2,936 · 103.61% ; Climbing 2,816.89 · 1,547.46 · 2,911 · 96.77% ; Footwear 2,591.34 · 1,373.59 · 2,910 · 89.05% ; Hiking 1,098.69 · 653.23 · 1,281 · 85.77% ; Water Sports 3,289.72 · 1,542.80 · 3,336 · 98.61% | L3 M06 |
| Seattle (S001), Dec 2025 totals: Revenue · Cost · Margin · Target · Attainment · sum of the seven ratios | $19,222.81 · $10,041.02 · $9,181.79 · $19,609 · 98.03% · 6.706 | L3 M06 |
| Denver (S013), Dec 2025 totals | $21,092.74 · $11,457.32 · $9,635.42 · $22,240 · 94.84% | L3 M06 |
| Colorado Springs (S015), Dec 2025 totals; categories below 85% / 85–95% | $24,833.92 · $12,933.20 · $11,900.72 · $25,341 · 98.00%; Climbing 84.98% / Apparel 89.01% | L3 M06 |
| Seattle (S001) 2025 monthly revenue, Water Sports: peak · months with no sales | $18,656.24 (Jul) · Jan and Nov 2025 | L3 M06 stretch |
| Seattle (S001) 2025 monthly revenue, Camping peak | $4,660.36 (Jun) | L3 M06 stretch |
| Months with sales (2022-01 → 2026-10) · stores incl. WEB | 58 · 40 | L3 M06 |

### Power BI Level 3 capstone (Module 10)

Computed with SQLite over `database/meridian.db` (same tables as the CSVs) and with `powerbi/level-3/module-04-advanced-dax-patterns/snippets/expected_values.py`. Conventions: cohort month = month of a customer's first OrderDate, months since = whole calendar months; ABC on all-years revenue with 70/90 cumulative-share cut-offs; currency = daily rate on OrderDate; partition sizes = Sales rows by OrderDate.

| Value | Number | Used in |
|---|---|---|
| Web sessions by year 2025 · 2026 (Jan–Oct) | 167,749 · 132,251 | L3 M10 |
| Web sessions by month, peaks: Jun 2025 · Dec 2025 · Jul 2026; Oct 2026 | 17,894 · 18,391 · 18,448; 12,143 | L3 M10 |
| Rows in the Date × Device × Channel aggregation table (669 days × 3 × 6 minus empty cells) | 11,858 | L3 M01, M10 |
| Sales rows by year 2022→2026 (incremental-refresh yearly partitions) | 27,933 · 31,924 · 35,749 · 39,694 · 34,202 | L3 M03, M10 |
| Sales rows 2026 by quarter Q1 · Q2 · Q3 · Q4 (Oct only); Aug · Sep · Oct 2026 | 7,078 · 11,385 · 12,538 · 3,201; 4,269 · 3,750 · 3,201 | L3 M10 |
| 2024-01 first-purchase cohort: size; retained at months 1 · 2 · 3 · 6 · 12 · 24 | 164; 9 · 11 · 15 (9.15%) · 17 · 7 · 6 | L3 M04, M10 |
| Cohort sizes 2024 Jan→Dec; cohort months total; largest cohort | 164 · 184 · 212 · 238 · 297 · 310 · 304 · 242 · 191 · 180 · 198 · 333; 58; 2022-07 (1,194) | L3 M04, M10 |
| ABC revenue by class A · B · C; last A product · last B product | $35,418,868.13 · $10,066,782.20 · $5,127,569.63; 1210 Classic Base Layer 510 (rank 130, 69.98%) · 1293 Granite Winter Boot 720 (rank 226, 89.87%) | L3 M04, M10 |
| ABC dynamic, Water Sports only · 2025 only | 24 / 12 / 13 · 130 / 97 / 116 | L3 M04, M10 |
| 2025 revenue in EUR (daily rates) · EUR (2025 average rate 0.954367) · GBP · CAD (daily) | 11,309,440.71 · 11,276,473.83 · 10,097,207.28 · 15,101,308.74 | L3 M04, M10 |
| All-years revenue in EUR (daily rates) | 48,240,285.27 | L3 M10 |
| Employees hierarchy depth distribution 1→5; subtree revenue E0008 Heidi Lee (Store Manager) | 1 · 1 · 5 · 40 · 208; $772,687.47 | L3 M04, M10 |
| Meridian Denver (S013) 2025 P&L: Revenue · Cost · Margin · Target · Attainment % | $182,726.87 · $98,586.71 · $84,140.16 · $201,923.00 · 90.49% | L3 M06, M10 |
| Denver 2025 by category attainment %: Footwear · Accessories · Climbing · Apparel · Hiking · Camping · Water Sports | 100.13 · 96.47 · 95.36 · 94.74 · 91.39 · 91.30 · 85.78 | L3 M10 |
| Denver October 2026: Revenue · Cost · Margin · Target · Attainment % | $10,069.36 · $5,571.68 · $4,497.68 · $10,707.00 · 94.04% | L3 M10 |
| Customers by Region (for OLS/RLS reasoning) West · East · Central · Mountain | 6,751 · 8,052 · 5,483 · 3,714 | L3 M10 |

### Power BI Level 3: enterprise architecture (Module 1)

Computed with SQLite over `database/meridian.db` table `WebSessions` (identical to `web_sessions.csv`; `Converted` is 0/1 in the database and True/False in the CSV).

| Value | Number | Used in |
|---|---|---|
| Conversions (sum of Converted) by device: Desktop · Mobile · Tablet | 6,659 · 11,228 · 1,259 (total 19,146) | L3 M01 lab |
| Attributed revenue by channel: Direct · Email · Organic Search · Paid Search · Referral · Social | $592,301.42 · $613,288.97 · $1,196,528.54 · $813,245.38 · $210,601.36 · $616,863.57 | L3 M01 |
| Rows in an aggregation at SessionDate × Device × Channel grain; distinct session days | 11,858 (669 days × 3 × 6 = 12,042 possible; 184 empty) · 669 | L3 M01 lab |
| Sessions · conversions · conversion rate by year: 2025 / 2026 (Jan–Oct) | 167,749 · 10,778 · 6.42% / 132,251 · 8,368 · 6.33% | L3 M01 lab |
| Sessions by hour of day (24 values) | min 12,222 (hour 3) · max 12,668 (hour 11); all between those | L3 M01 lab |
| Sessions in June / July 2026 (summer peak) | 17,937 · 18,448 | L3 M01 |
| Sessions by LandingCategory | between 42,499 (Footwear) and 43,046 (Camping): near-uniform | L3 M01 |
| 2026 (Jan–Oct) revenue by region: Online · East · West · Central · Mountain | $5,271,057.20 · $1,845,212.57 · $1,671,490.67 · $1,136,956.07 · $832,423.69 (sum = $10,757,140.20) | L3 M01 lab Part C |

### Power BI Level 3, Module 5: external tools (computed by the module author)

Method: pandas over `sales_all.csv`, `returns.csv` and `targets_monthly.csv` grouped by calendar year; YoY = (current − previous) ÷ previous; returns by ReturnDate.

| Value | Number | Used in |
|---|---|---|
| 2024 → 2025 YoY %: Units Sold (44,211 → 49,357) · Gross Margin ($4,815,626.61 → $5,445,304.14) · Order Count (22,860 → 25,485) · Return Count (2,758 → 2,982) · Target Revenue ($11,456,056 → $12,578,883) | 11.64% · 13.08% · 11.48% · 8.12% · 9.80% | L3 M05 checkpoint B |
| Total Revenue YTD to 30 June 2025 | $4,921,695.53 | L3 M05 checkpoint B, M09 stretch 2 |
| Largest columns by size (VertiPaq): `Sales[OrderLineID]` · `Sales[OrderID]` · `Customers[Email]` cardinality | 169,502 · 108,695 · 23,999 | L3 M05 Part F |


## Values computed by Tableau Level 1 authors

All values below were computed by module authors with pandas over `shared-data/data/` using the same definitions as the top of this file (Revenue = SUM(LineTotal)). Each lab states its method beside the checkpoint.


Extra answer-key values quoted in the Tableau Level 1 labs that are not in the generated tables above. All were computed with pandas on `data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv` and `customers.csv` on ProductID / StoreID / CustomerID, using the method stated, and re-verified during the Level 1 consistency pass. Reuse them rather than recomputing; if the generator changes, recompute all of them together.

### Tableau Averages and per-line values (Module 4, 7, 12)

| Value | Figure | Method |
|---|---|---|
| Mean line value, AVG(LineTotal) over 169,502 lines | $298.60 | `LineTotal.mean()` = 298.5995 (not AOV, which divides by orders) |
| AVG(LineTotal) by category | Water Sports $909.71 · Camping $326.59 · Climbing $234.70 · Hiking $205.90 · Footwear $196.79 · Apparel $186.49 · Accessories $112.73 | `groupby(Category).LineTotal.mean()` |
| Average order value (SUM / COUNTD OrderID) | $465.64 | matches Grand totals |
| Average units per order | 1.93 | 210,224 / 108,695 |
| Lines per order | 1.56 | 169,502 / 108,695 |
| Revenue per customer who bought | $2,227.11 | 50,613,219.96 / 22,726 |
| Revenue per store (all 40 incl. WEB) / physical stores only | $1,265,330.50 / $736,590.03 | 50,613,219.96 / 40; 28,727,011.13 / 39 |
| Realized unit price (SUM LineTotal / SUM Quantity) | $240.76 | vs AVG(UnitPrice) = $259.42 |
| Online revenue share, all years | 43.24% | 21,886,208.83 / 50,613,219.96 (by year: see "Revenue by channel and year") |
| House-brand (Meridian) revenue share | 31.59% | 15,987,709.41 / 50,613,219.96; Partner brands = $34,625,510.55 |
| In-store revenue (Channel = Store) | $28,727,011.13 | grand total minus Online |

### Tableau Monthly series (Modules 4, 5, 8, 10)

| Value | Figure |
|---|---|
| Number of months with sales | 58 (2022-01 to 2026-10); distinct order dates = 1,765 |
| Peak month overall | 2026-07 = $1,667,118.48 |
| Peak month of 2025 | 2025-07 = $1,590,105.83 |
| Lowest month | 2023-02 = $310,026.09 |
| First month | 2022-01 = $351,772.19 |
| Last month | 2026-10 = $786,398.48 |
| All Julys combined (discrete MONTH part) | $6,785,046.04 |
| Aug / Sep 2026 | $1,477,405.72 / $1,152,825.72 |
| 3-month moving average, Oct 2026 | $1,138,876.64 (mean of Aug–Oct 2026) |
| 3-month moving average, Jul 2025 | $1,373,539.47 (mean of May–Jul 2025) |
| Running total at Dec 2023 | $17,574,573.21 (2022 + 2023) |
| Jan–Oct 2025 (for the 2026 YTD comparison) | $9,504,432.82; Jan–Oct 2026 is 13.18% ahead |
| Water Sports, Jul 2025 | $888,515.65 |
| Months above $1.5M | Jul 2025, Dec 2025, Jun 2026, Jul 2026 |

### Tableau Category, subcategory and product detail (Modules 3, 5, 6, 8)

| Value | Figure |
|---|---|
| Water Sports / Online region | $8,479,866.43 |
| Water Sports share of each year's revenue | 2022 37.78% · 2023 37.62% · 2024 38.01% · 2025 39.23% · 2026 42.78% |
| Water Sports share with Accessories filtered out (re-based, the "wrong" figure) | 2025 41.62% · 2026 44.91% |
| Margin % by category | Climbing 46.99% · Water Sports 46.51% · Accessories 45.93% · Footwear 45.89% · Apparel 45.73% · Hiking 45.43% · Camping 44.71% |
| Six categories with Margin % ≥ 45% | $43,136,537.14 (total minus Camping) |
| Largest / smallest subcategory | Kayaks $4,903,817.80 / Water Bottles $487,114.91 |
| Kayaks units and gross margin | 6,175 units; $2,363,492.97 |
| Water Bottles units and gross margin | 6,415 units; $211,865.10 |
| Most units, any subcategory | Fleece, 7,291 units |
| Water Sports subcategories | Kayaks $4,903,817.80 · Dry Bags $4,387,992.34 · PFDs $3,799,266.50 · Paddleboards $3,427,034.63 · Paddles $3,320,775.67 |
| Camping subcategories | Sleeping Bags $1,664,000.88 · Tents $1,565,679.83 · Lanterns & Lighting $1,450,993.99 · Sleeping Pads $1,414,126.35 · Camp Kitchen $1,381,881.77 |
| Hiking: first / last subcategory | Navigation $1,237,137.21 / Trekking Poles $753,136.17 |
| Pareto: cumulative share after 5 bars (all Water Sports) | 39.20% |
| Pareto: 21st and 22nd subcategories | Winter Boots 79.55%; Helmets 81.50% → 22 of 35 subcategories reach 80% |
| Top 10 products combined | $6,881,731.20 (13.6% of revenue) |
| Mountain region top 10 products | Storm Paddle 160 $83,201.40 · Trail Kayak 330 $74,727.67 · Summit PFD 410 $74,367.88 · Expedition Kayak 960 $72,863.42 · Storm Kayak 710 $69,551.35 · Classic Dry Bag 600 $68,586.14 · Thermal Dry Bag 270 $65,249.52 · Expedition Paddle 330 $60,372.32 · Granite Kayak 470 $58,015.38 · Storm Paddle 190 $54,813.99 |
| Products whose name contains "Ultralight" | 18 products, $2,582,315.70 (largest Ultralight Paddle 510 $365,179.48; smallest Ultralight Rope 120 $24,312.22) |
| Distinct products per category (343 total) | Accessories 48 · Apparel 53 · Camping 49 · Climbing 48 · Footwear 48 · Hiking 48 · Water Sports 49 |
| Hiking vs Footwear gap | $857.62 overall; Footwear leads Hiking in West ($904,052 vs $866,881) and Mountain ($444,832 vs $437,544) |

### Tableau Stores and geography (Modules 3, 5, 6, 8, 12)

| Value | Figure |
|---|---|
| Physical stores: states / cities on the map | 27 states, 38 cities (WEB carries Denver head-office placeholder coordinates 39.7392, −104.9903) |
| Revenue by state, physical stores only, top 3 | CA $3,095,628.83 · CO $2,318,657.84 · PA $1,561,465.17 (CO would read $24.2M with WEB included) |
| Rank 1 store in each region | Central Meridian Grand Rapids S025 $823,480.17 · East Meridian Boston S029 $802,016.83 · Mountain Meridian Colorado Springs S015 $811,368.66 · West Meridian Flagstaff S011 $784,552.54 · Online WEB $21,886,208.83 |
| Stores with revenue > $1,000,000 | 1 (WEB only); two stores share the name Meridian Portland (S002 OR, S038 ME) and combine to $997,094.71 by Store Name |
| Bozeman (S016), February 2025 | 8 order lines totalling $2,067.87: $914.97, $59.99, $109.99, $112.49, $54.99, $299.97, $22.49, $492.98 |
| Portland S038 Camping, Mar / May 2026 | $2,123.68 / $2,385.39 (no sales in Apr 2026; Show Missing Values example) |
| New stores by year | Burlington S037 (opened 2024-06-02): 2024 $113,336.13 · 2025 $173,505.38 · 2026 $127,075.51; Tampa S039 (2024-07-19): $78,595.44 · $197,521.51 · $141,616.71; Portland S038 (2025-06-19): 2025 $100,981.11 · 2026 $141,545.08 |
| Physical stores with sales / revenue per store by year | 2022 36 / $145,817.13 · 2023 36 / $156,722.10 · 2024 38 / $155,978.08 · 2025 39 / $164,675.61 · 2026 39 / $140,668.79 |
| Store Budget 2026 (`messy/store_budget_2026_wide.csv` pivoted) | 480 rows; total $50,881,000; Jan column $4,149,000; S001 row $1,528,000 |

### Tableau Module 7 calculated-field checkpoints

| Value | Figure | Method |
|---|---|---|
| Discount Amount, SUM of Quantity × UnitPrice × Discount | **$3,982,066.65** | the row-level formula students write; quote this value |
| Gross sales SUM(Quantity × UnitPrice) | $54,595,408.07 | gross − net revenue = $3,982,188.11, i.e. $121.46 more than Discount Amount because each LineTotal is rounded to cents in the source |
| Discounted / undiscounted lines | 91,627 / 77,875 | `Discount > 0` |
| Online lines (StoreID = WEB) | 73,590 | |
| Price bands on UnitPrice (<50, 50–150, 150–500, 500+) | 19,217 · 52,156 · 80,341 · 17,788 lines | left-closed; no price sits exactly on a boundary (min 15.62, max 1,514.99) |
| Bins of 50 on UnitPrice | 28 non-empty bins; 0 bin 19,217 · 50 bin 25,992 · 100 bin 26,164 (busiest) | |
| Revenue by meteorological season | Winter $9,204,973.88 · Spring $12,050,084.35 · Summer $19,141,898.23 · Fall $10,216,263.50 | Dec–Feb, Mar–May, Jun–Aug, Sep–Nov |
| Customer age at order, AVG (year-boundary DATEDIFF) | 46.11 | bands: Under 25 20,371 lines (20.98) · 25–34 30,041 (29.50) · 35–44 29,947 (39.54) · 45–54 28,920 (49.57) · 55–64 30,161 (59.45) · 65+ 30,062 (69.58); ages 16–76 |
| Fiscal year label (FY starts 1 Oct) | FY2022 (Jan–Sep 2022) $6,080,399.80 · FY2023 $9,087,823.08 · FY2024 $10,200,281.80 · FY2025 $11,496,652.65 · FY2026 $12,961,664.15 · FY2027 (Oct 2026) $786,398.48 | |
| Weekend revenue (Sat/Sun) | $17,844,457.31 (59,635 lines) vs weekday $32,768,762.65 | |
| SKU category codes | ACC Accessories 24,886 lines · APP Apparel 27,737 · CAM Camping 22,893 · CLI Climbing 23,744 · FOO Footwear 24,763 · HIK Hiking 23,671 · WAT Water Sports 21,808 | |
| Products Raw (`messy/products_export_raw.csv`) | 361 rows after Data Interpreter; 343 distinct Product Id; 18 duplicate rows; null Unit Cost 13 rows (12 products); null List Price 31 rows (30 products); 8 colors, 6 sizes; 24 raw Category spellings → 7 clean; SUM(List Price) $98,743.36 once the `$` values are recovered ($90,873.67 with nulls) | |

### Tableau Loyalty, segments and margin detail (Module 12)

| Value | Figure |
|---|---|
| Revenue share by loyalty tier incl. blank tier | No tier 44.92% ($22,734,648.05) · Bronze 30.29% · Silver 16.95% · Gold 7.85% |
| Revenue per buying customer by tier | $2,213–$2,245 (tier does not predict spend) |
| Weekend Warrior share of revenue | 35.2% |
| Margin %: Online vs Store | 45.96% vs 46.07% |
| Margin %: house brand vs partner brands | 45.08% vs 46.45% |
| Compound annual growth 2022→2025 | 12.9% |
| Rolling 12 months to Oct 2026 vs prior 12 months | $13,068,366.99 vs $11,543,712.01 (+13.21%) |
| Jun–Aug share of a year's revenue / December share | 37.8% / 10.1% |
| Average line discount (unweighted) | 7.29% (matches Grand totals) |


## Values computed by Tableau Level 2 authors

All values below were computed by module authors with pandas over `shared-data/data/` using the same definitions as the top of this file (Revenue = SUM(LineTotal)). Each lab states its method beside the checkpoint.

### Tableau Level 2, Module 3: LOD expressions (computed by the module author)

Method: pandas over `sales_all.csv` joined to `products.csv` and `stores.csv`; first order date = min OrderDate per CustomerID; order value = SUM(LineTotal) per OrderID.

| Value | Number | Used in |
|---|---|---|
| Customers by first-order year 2022→2026 | 11,410 · 5,288 · 2,853 · 1,892 · 1,283 (sum 22,726) | L2 M03 |
| New-customer revenue by year 2022→2026 (order year = first-order year) | $8,207,620.96 · $3,804,289.00 · $2,146,906.17 · $1,448,347.65 · $954,223.29 | L2 M03 |
| Returning-customer revenue by year 2023→2026 | $5,562,663.25 · $8,318,940.77 · $10,367,311.96 · $9,802,916.91 | L2 M03 |
| Orders by value band: Under $100 / $100–500 / $500–1,000 / $1,000+ | 17,279 / 58,715 / 20,334 / 12,367 | L2 M03 |
| Revenue by value band | $1,079,838.61 / $15,430,410.66 / $14,310,918.24 / $19,792,052.45 (39.10%) | L2 M03 |
| Order value histogram, $100 bins: bin 0 / 100 / 200 / 300 / 400 / 1000; non-empty bins; largest order | 17,279 / 20,962 / 17,072 / 12,385 / 8,296 / 1,874; 59; SO-168464 $7,229.94 | L2 M03 |
| AVG of {FIXED [Order ID] : SUM} over lines (line-weighted) vs true AOV | $590.85 vs $465.64 | L2 M03 |
| Category share within region: Water Sports in Online / Central / East / Mountain / West | 38.75% / 40.17% / 39.96% / 39.70% / 38.65% | L2 M03 |
| Water Sports-in-Online as share of company (FIXED denominator, Region filter not in context) | 16.75% | L2 M03 |
| Customer lifetime revenue bands: Under $500 / $500–2,000 / $2,000–5,000 / $5,000+ (customers) | 2,338 / 9,515 / 9,510 / 1,363; max customer $12,636.23 | L2 M03 stretch |
| Orders placed on the customer's first day; within 365 days; max days since first order | 22,759 (33 customers had 2 first-day orders) · 46,083 · 1,763 | L2 M03 stretch |
| 2025 cohort (1,892 customers) revenue in 2025 / 2026 | $1,448,347.65 / $844,583.90 | L2 M03 stretch |


Extra answer-key values quoted in the Tableau Level 2 labs (`tableau/level-2/`) that are not in the generated tables or the appendices above. Computed with pandas over `data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv` and `customers.csv`, plus `data/L2-analyst/returns.csv`, `targets_monthly.csv`, `inventory_snapshots.csv`, `employees.csv` and `security_region_access.csv`; Module 9 values come from `module-09-analytics-pane-statistics/snippets/stats_check.py`; distances use the haversine formula with R = 6,371.0088 km (Tableau's geodesic DISTANCE differs by < 0.5%). Products are counted by **Product ID** (343; `ProductName` has only 341 distinct values because 1022/1028 share "Granite Sleeping Pad 860" and 1336/1339 share "Trail Gloves & Hat 560"). Re-verified during the Level 2 consistency pass; recompute all of them together if the generator changes.

### Tableau Module 1: data model

| Value | Number | Used in |
|---|---|---|
| Sales ⟗ Returns physically joined on OrderLineID: left join rows · revenue; inner join rows · revenue (lines dropped) | 169,502 · $50,613,219.96; 12,937 · $3,203,965.94 (156,565 lines dropped) | L2 M01 A4, M12 |
| Sales joined to Targets on StoreID + month + Category: S001 Camping Jan 2022 target shown vs true · whole table | 694 vs 347 (2 lines × 347) · 5,616,111,731 vs 57,267,737 (98×) | L2 M01 stretch, deck |
| Inventory rows · 2026 Jan–Oct naive SUM of Units On Hand | 147,320 (58 snapshots × 2,540 pairs) · 1,810,662 | L2 M01 C |
| Headcount by the store's Region (employees ⟕ stores) · by Employees.Region | East 91 · West 66 · Mountain 43 · Central 40 · Online 8 · Null 7 (head office) ; East 92 · West 67 · Mountain 44 · Central 41 · Online 9 · All 2 | L2 M01 D, M12 |
| Employees per physical store: mean · min · max | 6.2 · 4 · 9 | L2 M01 D |
| Store Budget 2026 (pivoted) vs 2026 revenue: S001 · S002 · WEB | 1,528,000 vs 134,965.97 (8.83%) · 1,291,000 vs 129,604.66 · 1,276,000 vs 5,271,057.20 (413%) | L2 M01 E |

### Module 2: Tableau Prep

| Value | Number | Used in |
|---|---|---|
| `products_export_raw.csv`: rows after Data Interpreter · Category members on 361 rows | 361 · Apparel 54, Footwear 54, Water Sports 52, Camping 51, Climbing 50, Hiking 50, Accessories 50 | L2 M02 A1–A2 |
| After dedupe: rows · Category members · UnitCost nulls · ListPrice range · colours · sizes | 343 · 53/49/49/48/48/48/48 · 13 → 12 · 15.62–1,514.99 · 8 · 6 | L2 M02 A3–A4 |
| Regional customer files: West · Central · East rows | 10,465 · 5,483 · 8,052 (24,000) | L2 M02 B1 |
| Loyalty tiers None / Bronze / Silver / Gold: all · West · Central · East | 10,737 / 7,318 / 4,073 / 1,872 · 4,707 / 3,123 / 1,800 / 835 · 2,437 / 1,719 / 908 / 419 · 3,593 / 2,476 / 1,365 / 618 | L2 M02 B |
| MarketingOptIn True · customers joined in 2025 · customers by Region (West / Mountain / Central / East) | 14,387 · 1,653 · 6,751 / 3,714 / 5,483 / 8,052 | L2 M02 B5, stretch |
| Products ⟕ 7-row category-manager lookup: rows · Water Sports products · inner join with one misspelled lookup row | 343 (0 null managers) · 49 · 294 | L2 M02 C2, stretch |
| Store × month aggregate: rows · rows in 2025 · WEB Jul 2025 revenue / orders | 2,214 (36 × 58 + S024 52 + S037 29 + S039 28 + S038 17) · 475 · $733,155.91 / 1,220 | L2 M02 C3, M10 |

### Tableau Module 4: LOD expressions II

| Value | Number | Used in |
|---|---|---|
| Customers by distinct order count 1 → 17 | 1,767 · 2,466 · 3,181 · 3,612 · 3,527 · 2,977 · 2,159 · 1,405 · 830 · 415 · 213 · 106 · 47 · 13 · 3 · 3 · 2 (sum 22,726; mean 4.78) | L2 M04 A2 |
| Orders by line count 1 / 2 / 3 / 4 · AVG of `{FIXED [Order ID] : COUNT}` over lines (the trap) · units per order | 65,521 / 29,999 / 8,717 / 4,458 · 1.98 · 1.93 | L2 M04 C |
| Kayaks revenue · share of Water Sports · online Kayaks · as share of all Water Sports (FIXED) · of online Water Sports (EXCLUDE) | $4,903,817.80 · 24.72% · $2,097,088.10 · 10.57% · 24.73% (online Water Sports $8,479,866.43) | L2 M04 D |
| Top product per subcategory: winners · their total · Kayaks · Jackets · Tents · smallest winner | 35 · $9,363,829.40 · Expedition Kayak 960 $662,568.73 · Ultralight Jacket 520 $168,851.21 · Trail Tent 690 $290,181.63 · Classic Hiking Boot 250 $91,993.97 | L2 M04 E, M12 |
| Customers with lifetime revenue ≥ $2,500 · ≥ $10,000 · median lifetime revenue | 8,181 · 12 · $1,922.77 | L2 M04 F |
| Customers who ever returned · share of 22,726 buyers · of 24,000 customers · returns per returner | 9,483 · 41.7% · 39.5% · 1–7 | L2 M04 G, M12 |
| Bought Camping · Water Sports · both | 13,709 · 13,248 · 8,513 (37.5%) | L2 M04 stretch |
| Mean of (last − first order) ÷ (orders − 1) over 20,959 repeat customers · mean / median of consecutive gaps | 294.8 days · 249.4 / 177 days | L2 M04 stretch |

### Tableau Module 5: advanced table calculations

| Value | Number | Used in |
|---|---|---|
| Rolling 12M (WINDOW_SUM −11,0) at Jan 2022 · Dec 2022 · Dec 2025 · Sep 2026 · visible points after INDEX() > 11 | $351,772.19 · $8,207,620.96 · $11,815,659.61 · $12,961,664.15 · 47 | L2 M05 A |
| YoY via LOOKUP(−12): Jan 2023 · Jun 2025 · Oct 2026 | 7.11% · −2.32% · 15.70% ($786,398.48 vs $679,695.64) | L2 M05 B, M12 |
| Oct 2026 revenue by category: Water Sports · Apparel | $161,333.10 · $134,811.91 | L2 M05 C |
| Dense rank of category revenue within year (Water Sports 1, Camping 2, Climbing 3, Accessories 7 every year) | Apparel 4/4/4/4/6 · Footwear 5/6/6/5/5 · Hiking 6/5/5/6/4 for 2022→2026 | L2 M05 D, M06 A, M12 |
| Top 3 stores per region (SUM LineTotal) | Central: Grand Rapids $823,480.17, Columbus $786,872.32, Minneapolis $773,866.04 · East: Boston $802,016.83, Philadelphia $799,340.73, Asheville $782,548.38 · Mountain: Colorado Springs $811,368.66, Bozeman $811,083.59, Denver $781,737.50 · West: Flagstaff $784,552.54, Los Angeles $782,301.61, Salt Lake City $780,678.32; 4th–5th: Chicago, St. Louis · Atlanta, Charlotte · Santa Fe, Jackson · San Diego, Seattle | L2 M05 E |
| Grand Rapids share of Central (all 8 stores) · of its top 3 | 13.43% · 34.54% | L2 M05 E |
| Pareto by Product ID: top product share · top 5 · first ≥ 50% · 70% · 80% (171st · 172nd) · 90% | 1.59% · 7.23% · 69 (50.02%) · 130 (69.98%) · 172 (79.94% · 80.16%; Alpine Approach Shoe 880, Alpine Knives & Tool 890) · 227 | L2 M05 F, M06 D, M12 |
| Pareto by Product Name (341 names): 170th · 171st | 79.94% · 80.16% (171 names reach 80%) | L2 M05 F |
| Record months (month beats all earlier months) | 13: Jan 2022 $351,772.19 · Mar 2022 $444,051.59 · Apr 2022 $584,602.52 · May 2022 $806,739.05 · Jun 2022 $946,133.29 · Jul 2022 $1,029,966.03 · Dec 2022 $1,072,145.08 · Jun 2023 $1,122,255.94 · Jul 2023 $1,184,343.11 · Dec 2023 $1,186,589.91 · Jun 2024 $1,373,751.16 · Jul 2025 $1,590,105.83 · Jul 2026 $1,667,118.48 | L2 M05 G, M12 |
| Portland ME (S038) × Camping: months with sales Jun 2025–Oct 2026 · gap · Feb / Mar / May 2026 · 3-month WINDOW_AVG at May 2026 unpadded / padded · at Jul 2026 | 16 of 17 · Apr 2026 · $681.21 / $2,123.68 / $2,385.39 · $1,730.09 / $2,254.53 · $2,501.23 | L2 M05 H |
| Last six months (May–Oct 2026) revenue · Jul 2026 share of trailing 12 months (Aug 2025–Jul 2026 $12,644,368.53) · Oct 2026 share | $7,988,364.99 · 13.18% · 6.02% | L2 M05 stretch |
| Top customer · top 10% of customers (2,272) share of revenue · customers sharing a lifetime total with another | C014616 $12,636.23 · 25.03% · 2,394 | L2 M05 stretch |

### Tableau Module 6: advanced charts

| Value | Number | Used in |
|---|---|---|
| Revenue by region 2024 → 2025 (growth) | Online $4,538,679.80 → $5,393,310.76 (+18.83%) · West $1,888,763.99 → $1,985,814.16 (+5.14%) · East $1,760,767.17 → $2,103,619.50 (+19.47%) · Central $1,297,646.07 → $1,329,703.38 (+2.47%) · Mountain $979,989.91 → $1,003,211.81 (+2.37%) | L2 M06 B, M12 RLS matrix |
| 2025 month-over-month change Feb → Dec | −103,980.95 · +273,471.49 · +188,721.89 · +338,496.72 · +153,363.83 · +248,167.62 · −226,443.23 · −414,389.38 (largest fall) · −269,577.58 · +104,992.93 · +741,849.65 (largest rise); sum Feb–Dec 1,034,672.99; Jan 2025 vs Dec 2024 ($1,341,078.74) −849,213.51 | L2 M06 C, M12 |
| Promo codes: first / last order date · days · per code-year 2022→2026 | 2022-01-01 / 2026-10-31 (all five) · 1,764 · 364 / 364 / 365 / 364 / 303 | L2 M06 E |
| Days trading to 2026-10-31: Burlington (opened 2024-06-02) · Tampa (2024-07-19) · Portland ME (2025-06-19) | 881 · 834 · 499 | L2 M06 E |
| 2025 store attainment: Salt Lake City · Minneapolis · San Diego · WEB · Tampa · Boston · Portland ME (revenue / target) | 97.53% ($167,482.23 / $171,723) · 97.04% ($171,196.04 / $176,423) · 96.92% ($152,174.91 / $157,014) · 96.54% ($5,393,310.76 / $5,586,732) · 88.89% ($197,521.51 / $222,198) · 87.29% ($174,364.10 / $199,742) · 54.17% ($100,981.11 / $186,416); 39 stores in the 80–100% band | L2 M06 F, M12 |
| Daily revenue 2025: max · 2nd · 3rd · min · weekday totals Sat / Sun / Mon | Sun 7 Dec $91,067.30 · Sat 6 Dec $78,783.22 · Sat 13 Dec $75,595.37 · Tue 25 Feb $5,775.02 · $2,041,492.95 / $2,070,230.74 / $1,494,696.07 | L2 M06 G, M12 |
| Margin % 2025 vs 2024, unrounded | 46.0855% vs 46.0128% (+0.0727 pts) | L2 M06 H |
| Subcategory revenue: top three · bottom three | Kayaks $4,903,817.80 · Dry Bags $4,387,992.34 · PFDs $3,799,266.50 · Sunglasses $557,167.23 · Headlamps $500,403.16 · Water Bottles $487,114.91 | L2 M06 stretch |

### Tableau Module 7: sets and interactivity

| Value | Number | Used in |
|---|---|---|
| Set = {West}: Water Sports · Camping revenue (share of category) | $3,564,670.21 (18.0%) · $1,371,983.91 | L2 M07 A1 |
| Set = {Online, West} by category | Water Sports $12,044,536.64 (60.7%) · Camping $4,635,498.10 (62.0%) · Climbing $3,459,674.82 · Apparel $3,190,507.37 · Footwear $3,031,561.18 · Hiking $2,999,209.66 · Accessories $1,748,986.32; total $31,109,974.09; rest $19,503,245.87; 2025 only $7,379,124.92 | L2 M07 A2, stretch |
| Set = {West, Mountain}: total · Water Sports share within | $13,875,787.39 · 39.0% | L2 M12 D1 |
| Top 10 products by revenue: total · return-rate range | $6,881,731.20 · 2.86% (Expedition Paddle 330) – 4.71% (Storm Kayak 710) | L2 M07 F |
| Products with return rate > 5% (returns ÷ lines) · of which Apparel / Footwear · Top 10 ∩ > 5% · Top 50 ∩ > 5% | 189 · 53 / 48 · 0 · 5 (Granite Paddleboard 470 5.32%, Lite Kayak 360 5.29%, Ridge Sleeping Pad 870 5.97%, Storm Lanterns & Lighting 110 5.13%, Granite Lanterns & Lighting 970 5.24%) | L2 M07 F, stretch |

### Tableau Module 8: maps and spatial

| Value | Number | Used in |
|---|---|---|
| Physical-store revenue (all minus Online) · physical-store order lines | $28,727,011.13 · 95,912 | L2 M08 A1, F |
| Store pairs within 100 km: Denver–Boulder · Denver–Colorado Springs (no other pair) · Albany–Boston · Pittsburgh–Philadelphia | 38.89 km · 101.71 km · 223 km · 414 km | L2 M08 A2, stretch |
| Km to Denver HQ (39.7392, −104.9903): farthest · 2nd · nearest · 2nd nearest · mean of 38 stores | Portland ME 2,894.9 · Boston 2,841.3 · Boulder 38.9 · Colorado Springs 101.7 · 1,574.4 | L2 M08 C–D |
| Store-channel revenue by state: states · CO · PA · NC · AZ · MT | 27 · $2,318,657.84 · $1,561,465.17 · $1,559,552.21 · $1,538,535.43 · $811,083.59 | L2 M08 E1, M12 |
| State YoY 2025 vs 2024 (store channel): CA · CO · PA · NC · AZ · min · max · FL · IL · WA · ME | −2.27% · −1.41% · −4.72% · +6.99% · +10.04% · OH −16.99% · VT +53.09% · +48.32% · −8.31% · −7.61% · null (no 2024) | L2 M08 E2, M12 |
| Trailhead events, distance to nearest store | Rocky Mountain Trail Fest–Boulder 45.58 km · Blue Ridge Paddle Weekend–Asheville 36.51 km · Sierra Alpine Clinic–Reno 51.67 km · Cascade Summit Run–Seattle 94.29 km · Moab Desert Trek–Salt Lake City 315.13 km (2 inside a 50 km ring) | L2 M08 G, stretch |
| Denver store category mix | Water Sports 39.58% · Camping 14.72% · Climbing 11.78% · Apparel 9.67% · Footwear 9.67% · Hiking 8.75% · Accessories 5.83% | L2 M08 stretch |
| AREA of a 50 km BUFFER | ≈ 7,854 km² (π × 50²) | L2 M08 stretch |

### Tableau Module 9: analytics pane and statistics

| Value | Number | Used in |
|---|---|---|
| Discount rate vs margin % across 35 subcategories: r · R² · slope · intercept · t (33 df) · p · x range · extremes | −0.0946 · 0.0090 · −1.1369 · 0.5408 · −0.546 · 0.5887 · 6.94%–7.61% · Winter Boots 7.20% / 42.12%, Carabiners & Hardware 7.44% / 49.06% | L2 M09 B |
| Physical stores, all years: revenue range · AOV range · units range · corr(revenue, units) · corr(revenue, AOV) | $242,526.19 (Portland ME) – $823,480.17 (Grand Rapids) · $442.18 (Richmond) – $490.30 (Tampa) · 996 – 3,369 · 0.990 · 0.034 | L2 M09 C |
| Reference k-means (k = 3, standardised): new-store cluster · other two (by AOV) | Burlington, Portland ME, Tampa: mean revenue $358,058.96, units 1,473 · 25 stores (AOV ≈ $472.85, revenue ≈ $778K) / 11 stores (≈ $452.79, ≈ $745K) | L2 M09 C, M12 E2 |
| Order Value box plot by Category (marks · Q1 · median · Q3 · upper whisker) | Accessories 23,122 · 109.98 · 229.98 · 494.95 · 1,070.96; Apparel 25,433 · 176.24 · 308.73 · 579.96 · 1,184.98; Camping 21,428 · 274.99 · 446.23 · 764.98 · 1,499.95; Climbing 22,107 · 194.99 · 369.98 · 659.97 · 1,355.97; Footwear 23,085 · 174.98 · 309.99 · 588.98 · 1,209.97; Hiking 22,124 · 175.47 · 336.73 · 624.98 · 1,297.47; Water Sports 20,159 · 656.24 · 1,004.99 · 1,449.99 · 2,639.98; total marks 157,458 | L2 M09 D |
| All orders: median · Q1 · Q3 of Order Value | $294.98 · $148.49 · $589.97 | L2 M09 D |
| Store revenue vs square feet (39 stores): slope · intercept · r · R² · p · predicted Orlando (2,727 sq ft) · Boise (21,842) | −1.193 $/sq ft · $749,729.64 · −0.065 · 0.0043 · 0.693 · $746,476 · $723,673 | L2 M09 E |
| Residuals: Portland ME · Tampa · Burlington · Richmond · Madison · Grand Rapids · Bozeman · Boston; fit without the 3 new stores (slope · R² · p · residual SD) | −$501,052 · −$315,999 · −$309,891 · −$57,440 · −$35,565 · +$79,134 · +$74,885 · +$74,449; −0.199 · 0.0020 · 0.795 · ≈ $28.5K (≈ $116K with them) | L2 M09 E |
| Water Sports Jul 2026: revenue · lines · units · Kayaks · Dry Bags · PFDs · Paddles · Paddleboards · stores / WEB; WS monthly mean · SD; Jul 2025 | $899,520.62 · 984 · 1,229 · $238,892.85 · $188,599.38 · $176,481.40 · $152,106.55 · $143,440.44 · $475,806.65 / $423,713.97; $342,049.77 · $241,458.55; $888,515.65 | L2 M09 F |
| Category totals: 25th percentile · 75th percentile (linear interpolation) | $4,873,482.15 · $6,524,675.19 | L2 M09 G |
| Naive seasonal forecast (same month last year × 1.12): Nov 2026 → Apr 2027 · six-month total · MAPE on 2026 Jan–Oct vs flat 2025 mean | $878,851.20 · $1,709,722.81 · $574,939.55 · $590,570.87 · $883,182.81 · $1,052,335.01 · ≈ $5.69M · 5.8% vs 38.6% | L2 M09 A, M12 E1 |
| Daily revenue (1,765 days) polynomial R²: degree 1 · 2 · 3 · 6 | 0.154 · 0.154 · 0.160 · 0.183 | L2 M09 stretch |

### Tableau Module 10: performance

| Value | Number | Used in |
|---|---|---|
| Distinct (Order Value $250 band, Category) pairs · bands · top band | 159 · 25 · $7,000 | L2 M10 B1 |
| Order Date ≥ 2024-01-01: lines · orders · revenue | 109,645 (35,749 + 39,694 + 34,202) · 70,291 · $33,038,646.75 | L2 M10 B4 |
| Store × month aggregated extract rows · with Category left visible | 2,214 · 15,269 | L2 M10 B9 |
| COUNTD(UPPER(Email)) on Customers alone · with a Sales field in the view | 24,000 · 22,726 | L2 M10 B5 |

### Tableau Module 11: Cloud and RLS

| Value | Number | Used in |
|---|---|---|
| Stores × security_region_access cross join | 280 rows (40 × 7) | L2 M11 B2, M12 |
| 2025 target by region (for the RLS matrix) | West $2,120,542 · Mountain $1,082,348 · Central $1,428,293 · East $2,360,968 · Online $5,586,732 | L2 M12 Part 4 |
| `snippets/sample_admin_insights.csv`: most-viewed view · stale views (0 in 90 days) · total views · Prod / Dev / Default | Sales Overview 1,842 (61 unique viewers) · 7 · 8,166 · 8,015 / 132 / 19 | L2 M11 E |

### Tableau Module 12: capstone extras

| Value | Number | Used in |
|---|---|---|
| Jan–Oct 2026 vs Jan–Oct 2025: orders · AOV | 21,946 vs 19,266 (+13.91%) · $490.16 vs $463.63 | L2 M12 2.2 |
| Rolling 12 months to Oct 2026 vs to Oct 2025 | $13,068,366.99 vs $11,543,712.01 (+13.21%) | L2 M12 T1 |
| 2025 revenue from the 2022 cohort | $6,007,868.57 (50.8% of 2025) | L2 M12 L2 |
| Store-product pairs at zero stock on 2026-10-31 · below reorder point by category (top two) · stores with 5 pairs below | 42 · Apparel 16, Camping 14 · S001, S020, S026, S030 | L2 M12 3.4 |
| Units on hand all-time month-end max · units sold Oct 2026 · Jun 2026 · months of cover at Oct 2026 | Jun 2024 236,216 · 3,963 · 5,482 · 33.9 | L2 M12 3.4 |
| Winter Boots return rate · return rate of 2022 lines · of 2026 lines | 16.45% · 7.78% · 7.12% | L2 M12 Part 6 |


## Values computed by Tableau Level 3 authors

All values below were computed by module authors with pandas over `shared-data/data/` using the same definitions as the top of this file (Revenue = SUM(LineTotal)). Each lab states its method beside the checkpoint.

### Tableau Level 3, Module 3: Dashboard design systems (computed by the module author)

Method: pandas over `data/L3-enterprise/web_sessions.csv` (sessions = distinct SessionID; conversion = mean of Converted; revenue = SUM(RevenueAttributed)); YoY from the tables above; WCAG 2.1 contrast = (L1 + 0.05) / (L2 + 0.05) with relative luminance from linearised sRGB (`snippets/contrast_check.py`).

| Value | Number | Used in |
|---|---|---|
| KPI tile 2025 vs 2024: Orders YoY · Margin % change | 25,485 vs 22,860 = +11.48% · 46.09 − 46.01 = +0.08 pts | L3 M03 |
| KPI tile 2026 (Jan–Oct) vs 2025: Revenue · Orders | −8.96% · 21,946 vs 25,485 = −13.89% | L3 M03 |
| Web sessions by year 2025 · 2026 (Jan–Oct): sessions · conversion · revenue | 167,749 · 6.43% · $2,285,237.00 ; 132,251 · 6.33% · $1,757,592.24 (sessions −21.16%, revenue −23.09%) | L3 M03 |
| Web sessions by landing category (sessions · conv %) | Camping 43,046 · 6.47; Accessories 43,000 · 6.42; Hiking 42,938 · 6.23; Climbing 42,896 · 6.53; Water Sports 42,870 · 6.38; Apparel 42,751 · 6.28; Footwear 42,499 · 6.37 | L3 M03 |
| Web sessions, highest month (sessions · revenue) · lowest month | Dec 2025 18,391 · $250,336.86 · Feb 2026 10,833 | L3 M03 |
| Web sessions: add-to-cart rate · avg pages · avg duration · revenue per converted session | 18.07% · 4.00 · 902 s · $211.16 | L3 M03 |
| Contrast on white, Meridian palette: forest · moss · slate · amber · sand · berry · teal · charcoal | 7.55 · 2.17 · 4.36 · 2.60 · 1.66 · 9.86 · 4.67 · 9.90 (`#333333` = 12.63) | L3 M03 |
| Contrast on white, Meridian Green steps 1–7 | 1.12 · 1.44 · 1.90 · 2.55 · 3.56 · 5.12 · 12.13 | L3 M03 |
| Contrast on white, Meridian Amber-Slate steps 1–7 · caption grey `#5F6B6E` | 4.58 · 2.60 · 1.70 · 1.13 · 2.07 · 4.36 · 8.80 · 5.50 | L3 M03 |
| Stores with no rows: Region = Online AND Format = Flagship (empty-state test) | 0 rows (WEB's Format is Online) | L3 M03 |
| Top 10 physical stores ranked by Store Name only (the two Meridian Portland stores merge) | Meridian Portland $997,094.71 = S002 $754,568.52 + S038 $242,526.19 | L3 M03 |

### Tableau Level 3, Module 2: Advanced Prep and automation (computed by the module author)

Method: pandas over `L1-core/sales_all.csv` (= the 58 `sales_monthly/` files); RFM per CustomerID with Recency = days from MAX(OrderDate) per customer to 2026-10-31, Frequency = distinct OrderID, Monetary = SUM(LineTotal); quintile score = ceil(rank × 5 ÷ 22,726), ties broken by CustomerID; reproduced by `tableau/level-3/module-02-advanced-prep/snippets/rfm_score.py`.

| Value | Number | Used in |
|---|---|---|
| Store × month rows for 2025 / 2026 (RunYear filter) | 475 · $11,815,659.61 · 25,485 orders / 400 · $10,757,140.20 · 21,946 orders | L3 M02 |
| `snippets/sales_2026-11.csv` (40 lines, 23 orders SO-208801…SO-208823, 2026-11-01…11-18; renumbered in the Level 3 consistency pass so it never overlaps Module 1's `new_rows_2026-11.csv`, SO-208696…SO-208709) | $13,023.14 revenue · $7,059.00 cost · 58 units; folder total after drop-in 169,542 lines · $50,626,243.10 | L3 M02 |
| RFM segments over 22,726 buyers (+1,274 never purchased) | Loyal 5,687 · Lost 3,573 · Recent 3,493 · Champions 3,404 · Big Spenders 2,644 · Needs Attention 2,026 · At Risk 1,899 | L3 M02 |
| Quintile band sizes; customers scoring 555 / 111 | 4,545 × 4 + 4,546 per dimension; 775 / 1,099 | L3 M02 |
| Recency band edges (days): R5 0–66 · R4 66–135 · R3 135–267 · R2 267–466 · R1 466–1,764; Frequency F5 ≥ 7 orders; Monetary M5 ≥ $3,400.39 | — | L3 M02 |
| web_sessions.csv: identified sessions · converted sessions | 126,000 · 19,146 | L3 M02 |

### Level 3, Module 6: Tableau Pulse and AI (computed by the module author)

Method: pandas over `sales_all.csv` joined to `products.csv` and `stores.csv`; `returns.csv` joined to sales on OrderLineID; `targets_monthly.csv`. Revenue = SUM(LineTotal); Orders = distinct OrderID; Margin % = (Revenue − Cost) ÷ Revenue; Online Share % = Online revenue ÷ revenue; Return Rate (Order Date basis) = returns of the month's order lines ÷ that month's order lines; Return Rate (Return Date basis) = returns dated in the month ÷ order lines dated in the month. Current period for Pulse examples = October 2026 (last complete month).

| Value | Number | Used in |
|---|---|---|
| 2026 target total (3,360 rows: 40 stores × 7 categories × 12 months) · monthly average (Pulse Revenue goal) | $13,252,487.00 · $1,104,373.92 | L3 M06 checkpoint A.1 |
| 2026 target by month Jan→Dec | 580,333 · 592,058 · 836,938 · 957,031 · 1,369,585 · 1,715,226 · 1,777,435 · 1,551,977 · 1,236,548 · 823,556 · 905,900 · 905,900 | L3 M06 Part A |
| 2025 target monthly average · 2025 average monthly orders (Pulse Orders goal) | $1,048,240.25 · 2,123.75 (25,485 ÷ 12) | L3 M06 Part A |
| Monthly revenue 2026 Jan→Oct | $513,338.88 · $527,295.42 · $788,556.08 · $939,584.83 · $1,327,478.47 · $1,577,138.12 · $1,667,118.48 · $1,477,405.72 · $1,152,825.72 · $786,398.48 | L3 M06 Parts A–B |
| Monthly orders 2026 Jan→Oct | 1,392 · 1,322 · 1,796 · 2,022 · 2,486 · 2,754 · 2,904 · 2,783 · 2,393 · 2,094 (Jul 2025 2,604; Oct 2025 1,819) | L3 M06 |
| Monthly Margin % 2026 Jan→Oct | 45.68 · 46.46 · 46.41 · 46.24 · 46.21 · 45.86 · 46.12 · 46.32 · 46.15 · 45.61 (2026 YTD 46.11) | L3 M06 |
| Monthly order lines 2026 Jan→Oct | 2,190 · 2,069 · 2,819 · 3,156 · 3,851 · 4,378 · 4,519 · 4,269 · 3,750 · 3,201 (sum 34,202) | L3 M06 |
| Returns by Return Date month 2026 Jan→Oct (Return Date basis rate %) | 380 (17.35) · 188 (9.09) · 208 (7.38) · 227 (7.19) · 237 (6.15) · 273 (6.24) · 321 (7.10) · 315 (7.38) · 293 (7.81) · 298 (9.31); 2026 total 2,740 = 8.01% | L3 M06 Part A, P8 |
| Returns of 2026 order lines by order month Jan→Oct (Order Date basis rate %) | 214 (9.77) · 165 (7.97) · 237 (8.41) · 232 (7.35) · 244 (6.34) · 306 (6.99) · 310 (6.86) · 321 (7.52) · 308 (8.21) · 99 (3.09); 2026 total 2,436 = 7.12% | L3 M06 Part A, E |
| Oct 2026 vs Sep 2026 · vs Oct 2025 | −$366,427.24 (−31.79%) · +$106,702.84 (+15.70%) | L3 M06 checkpoint B, P1–P2 |
| Oct 2026 vs Oct 2025 by region (delta) | Online +$66,677.14 · East +$25,899.39 · Mountain +$8,450.59 · Central +$6,165.65 · West −$489.93 | L3 M06 P3 |
| Oct 2026 vs Sep 2026 by region (delta) · by category, largest | Online −$221,469.23 · East −$64,874.88 · Central −$49,119.96 · West −$19,397.25 · Mountain −$11,565.92; Water Sports −$291,587.28 | L3 M06 Part B |
| Jul 2026 record month vs Jul 2025 · vs Jun 2026 | $1,667,118.48 vs $1,590,105.83 (+4.84%) · vs $1,577,138.12 (+5.71%); top contributor vs Jul 2025 Online +$56,797.41, vs Jun 2026 Online +$42,057.75 | L3 M06 P4 |
| Orders Oct 2026 vs Oct 2025 · Jan–Oct 2026 vs Jan–Oct 2025 | 2,094 vs 1,819 (+15.12%) · 21,946 vs 19,266 (+13.91%) | L3 M06 P7 |
| Jan–Oct 2026 Margin % · Online Share % · vs Jan–Oct 2025 | 46.11% · 49.00% · (46.08% · 45.03%) | L3 M06 Part E |
| Online share record month | Sep 2026 52.22% (next: Apr 2026 50.56%, Aug 2026 49.96%) | L3 M06 Part E |
| Online share of distinct orders, all years · 2026 (A4 planted error vs revenue share 43.24% · 49.00%) | 43.39% (47,162 ÷ 108,695) · 48.97% | L3 M06 A4 |
| Rolling 13 months to Oct 2026 (WINDOW_SUM −12..0, planted error) | $13,748,062.63 (correct 12-month $13,068,366.99) | L3 M06 A1 |
| Average of per-line margin ratios, all years · 2025 (A3 planted error vs 46.02%) | 44.61% · 44.67% | L3 M06 A3 |
| Online Oct 2026 vs Oct 2025 · Jan–Oct 2026 vs Jan–Oct 2025 | $380,489.98 vs $313,812.84 (+21.25%) · $5,271,057.20 vs $4,280,138.47 (+23.15%) | L3 M06 stretch 1 |
| Water Sports Jul 2025 detail: lines · units · orders · average line (vs all-time WS average line) | 919 · 1,160 · 824 · $966.83 ($909.71) | L3 M06 Part D |
| Water Sports Jul 2025 by subcategory | Kayaks $225,715.64 · Dry Bags $186,839.01 · PFDs $167,322.37 · Paddleboards $162,686.51 · Paddles $145,952.12 | L3 M06 Part D |
| Water Sports Jul 2025 by region (lines) · top brand | Online $408,374.73 (439) · East $171,141.60 (174) · West $131,816.21 (137) · Central $97,237.58 (95) · Mountain $79,945.53 (74) · Meridian $263,065.81 | L3 M06 Part D |
| Water Sports Jun 2025 · Jul 2024 · Jul 2026; WS share of Jul 2025 revenue · of Jul 2026 | $719,315.98 · $692,326.07 · $899,520.62; 55.88% · 53.96% | L3 M06 Part D |
| Meridian Portland ME (S038): lines · orders · AOV · 2025 / 2026 revenue · months with sales | 814 · 519 · $467.30 · $100,981.11 / $141,545.08 · 17 (first order 2025-06-20) | L3 M06 Part D |
| Physical-store revenue from 2025-06-19 to 2026-10-31: S038 rank · 39-store mean · smallest | 20 of 39 ($242,526.19) · $242,477.52 · S020 $206,742.59 | L3 M06 Part D |
| Q3 2026 revenue · online share · Q3 2025 revenue | $4,297,349.92 · 49.57% · $3,903,041.65 | L3 M06 |


These numbers are quoted in Tableau Level 3 labs, the capstone brief, rubric and walkthrough but were not in the generator's tables or the appendices above when the modules were written (the Module 1, 2, 3 and 6 authors appended their own sections above; this section holds what Modules 4, 8 and 10 reported). Method unless stated: pandas over `data/L1-core/sales_all.csv` joined to `products.csv`, `stores.csv` and `customers.csv`, `data/L2-analyst/inventory_snapshots.csv`, `returns.csv` and `targets_monthly.csv`, and the module snippets named; every value was re-computed during the Level 3 consistency pass (2026-11-19).

### Tableau Level 3, Module 4: Advanced calculations and data scaffolding

Campaign revenue = SUM(LineTotal) for OrderDate between StartDate and EndDate inclusive (`module-04-advanced-calculations/snippets/campaigns.csv`, 8 invented campaigns); last movement = max SnapshotDate with UnitsOnHand > 0 per (StoreID, ProductID); months since = whole calendar months to 2026-10-31; regex counts with Python `re` and the lab's patterns; retention = distinct customers of the cohort active in each quarter ÷ cohort size (cohort = quarter of the customer's first order).

| Value | Number | Used in |
|---|---|---|
| S038 Meridian Portland (ME) × Camping, Jun 2025 – Oct 2026: months · months with sales · window revenue · order lines | 17 · 16 (Apr 2026 = $0) · $32,272.75 · 101 | L3 M04 checkpoint A |
| S038 × Camping spot months: Aug 2025 · Jan 2026 · Mar 2026 · May 2026 · Jul 2026 | $5,194.05 · $161.99 · $2,123.68 · $2,385.39 · $3,176.35 | L3 M04 Part A, M10 Products tab |
| Store × product combinations with zero units on 2026-10-31 (of 2,540); by region West · Central · East · Mountain · Online | 42; 15 · 12 · 10 · 5 · 0 | L3 M04 checkpoint B |
| Months since last movement 0 · 1 · 2 · 4 (combinations) | 2,498 · 36 · 5 · 1 | L3 M04 checkpoint B |
| Zero-stock combinations by month-end Nov 2025 → Oct 2026 | 52 · 57 · 59 · 33 · 17 · 7 · 9 · 4 · 7 · 9 · 18 · 42 | L3 M04 Part B |
| Units on hand at 2026-09-30 (anchor moved one month) | 169,301 | L3 M04 Part B |
| Store-product pairs below reorder point at 2026-10-31 · at or below; by region West · Central · East · Mountain · Online (below) | 69 · 90; 26 · 20 · 15 · 8 · 0 | L3 M10 Stores tab |
| Campaign Days scaffold rows (8 campaigns × days in window); days 2025-01-01 → 2026-10-31 with 0 · 1 · 2 live campaigns | 220; 456 · 206 · 7 | L3 M04 checkpoint C |
| Revenue inside each campaign (days): Summer Trail 2026 · Summer Trail · Holiday Gift Guide · Fall Layers · Black Friday Week · Spring Kickoff · Memorial Day Paddle · New Year Reset | $2,324,024.33 (42) · $2,062,060.44 (42) · $1,304,570.15 (24) · $749,281.30 (28) · $701,055.49 (14) · $640,060.18 (28) · $543,946.57 (14) · $466,876.37 (28) | L3 M04 checkpoint C |
| Campaign revenue total (overlap days counted twice) · deduplicated · the 1–7 Dec 2025 overlap · average daily revenue inside / outside campaigns | $8,791,874.83 · $8,364,409.10 · $427,465.73 · $39,269.53 / $31,158.75 | L3 M04 Part C |
| Revenue in the last 3 · 6 months to 2026-10-31 (strict > start, inclusive end) | $3,416,629.92 · $7,988,364.99 | L3 M04 checkpoint D |
| Range growth: rolling 12 to 2026-10-31 vs rolling 12 to 2025-10-31 | $13,068,366.99 vs $11,543,712.01 = +13.21% | L3 M04 checkpoint D, M10 |
| Products per SKU category code ACC · APP · CAM · CLI · FOO · HIK · WAT | 48 · 53 · 49 · 48 · 48 · 48 · 49 (one category each) | L3 M04 checkpoint E |
| Order lines per SKU category code ACC · APP · CAM · CLI · FOO · HIK · WAT | 24,886 · 27,737 · 22,893 · 23,744 · 24,763 · 23,671 · 21,808 | L3 M10 Products tab |
| Revenue by Promo Pct 5 · 10 · 15 · 25 (INT of the trailing digits) | $5,160,483.19 · $10,050,926.73 · $4,561,681.34 · $4,080,750.16 | L3 M04 checkpoint E |
| Customer email domains mail.example.org · example.com · inbox.example.net | 8,014 · 8,010 · 7,976 (= 24,000) | L3 M04 checkpoint E |
| Products whose name contains the whole word "Pro" · their revenue | 32 · $4,191,487.08 | L3 M04 checkpoint E |
| 2024-Q1 first-order cohort size; retention % at quarters 1 → 11 since cohort | 560; 22.9 · 25.9 · 27.1 · 20.0 · 27.0 · 29.1 · 28.4 · 18.2 · 26.2 · 29.3 · 9.5 (partial 2026-Q4) | L3 M04 checkpoint F |
| 2024-Q1 cohort active customers at quarters 1 → 11 | 128 · 145 · 152 · 112 · 151 · 163 · 159 · 102 · 147 · 164 · 53 | L3 M04 Part F |
| 2024-Q2 · Q3 · Q4 cohort sizes; their quarter-1 retention | 845 · 737 · 711; 26.2% · 27.0% · 19.0% | L3 M04 checkpoint F |
| Sankey stretch: Water Sports → Store · Water Sports → Online · Accessories → Online | $11,359,020.51 · $8,479,866.43 · $1,216,313.58 | L3 M04 stretch 1 |

### Tableau Level 3, Module 8: Statistics and advanced analytics with TabPy

Method: `module-08-statistics-advanced-analytics/snippets/train_churn.py` (RFM at 2026-04-30; label = no order 2026-05-01..2026-10-31; `numpy.random.default_rng(42)` 80/20 split; logistic regression by numpy gradient descent, 4,000 epochs, learning rate 0.1), `prep_churn_score.py`, `anomaly_months.py` (numpy population `std`), `forecast_compare.py` (seasonal-naive × trailing-12-month growth fallback; statsmodels Holt-Winters when installed). All reproduced with pandas 3.0 / numpy 2.5 and no optional libraries.

| Value | Number | Used in |
|---|---|---|
| Churn training set: labelled customers · churned (rate) · train / test split | 21,829 · 11,357 (52.03%) · 17,463 / 4,366 | L3 M08 checkpoint A |
| Churn model hold-out: accuracy · always-predict-majority baseline · AUC | 0.5050 · 0.5069 · **0.4992** (no signal: orders are assigned to customers at random in the synthetic data) | L3 M08, M10 D2 |
| Standardised coefficients recency · frequency · monetary · intercept | +0.0356 · −0.0232 · +0.0072 · +0.0946 | L3 M08 Part A |
| Scores as of 2026-10-31 over 22,726 buyers: mean · median · min · max · customers ≥ 0.5 | 0.5222 · 0.5202 · 0.4851 · 0.5756 · 22,608 | L3 M08 checkpoint B1, M10 |
| Score histogram, 0.01 bins from 0.48 | 2 · 116 · 2,309 · 8,724 · 7,139 · 2,653 · 1,083 · 420 · 212 · 68 | L3 M08 checkpoint B2 |
| Top-50 at-risk by Monetary (risk ≥ 0.5): first · 50th · sum of Monetary · mean risk | C014616 $12,636.23 (0.5058) · C010992 $8,565.30 · $471,562.65 · 0.5127 | L3 M08 checkpoint B3 |
| Mean risk by Segment (Family Camper · Professional Guide · Serious Enthusiast · Urban Casual · Weekend Warrior) and by Loyalty Tier (Bronze · Gold · Silver · None) | 0.5222 · 0.5229 · 0.5222 · 0.5222 · 0.5220; 0.5223 · 0.5224 · 0.5220 · 0.5221 | L3 M08 checkpoint B4 |
| Top decile threshold (P90) · customers in it · of whom Monetary ≥ $5,000; highest scores | 0.5373 · 2,281 · 35; C021602 0.5756 · C023235 0.5756 · C019067 0.5753 | L3 M10 Churn tab |
| Prep batch scoring Risk Band counts Typical (< 0.52) · Elevated · High (≥ 0.55) | 11,108 · 10,916 · 702 (mechanical cut-points, not action tiers) | L3 M08 checkpoint E |
| Monthly revenue 2022-01 → 2026-10 (58 months): mean · population SD | $872,641.72 · $367,015.86 | L3 M08 checkpoint C1 |
| z-scores: Jul 2026 · Jul 2025 · Jun 2026 · Dec 2025 · Feb 2023 (lowest) | 2.165 (the only \|z\| > 2) · 1.955 · 1.920 · 1.782 · −1.533 | L3 M08 checkpoint C1 |
| Seasonally adjusted z: Feb 2026 index · z (the only \|z\| > 2) | 1.362 · 2.132 | L3 M08 stretch 1 |
| Isolation forest (numpy fallback) top five scores Jul 2026 · Jul 2025 · Jun 2026 · Feb 2023 · Dec 2025; 95th-percentile cut-off | 0.690 · 0.645 · 0.643 · 0.633 · 0.620; 0.634 | L3 M08 checkpoint C2 |
| Python fallback forecast Nov 2026 → Apr 2027; six-month total; growth ratio; backtest MAPE | $888,327.62 · $1,728,158.30 · $581,138.97 · $596,938.84 · $892,705.94 · $1,063,682.06; $5,750,951.72; 1.1321; 5.9% | L3 M08 checkpoint D |

### Level 3 capstone (Module 10, Tableau)

Method: pandas as above; October 2026 = OrderDate (or ReturnDate) in 2026-10; targets from `targets_monthly.csv` Year 2026; web sessions from `data/L3-enterprise/web_sessions.csv`.

| Value | Number | Used in |
|---|---|---|
| Both November test files loaded (M01 20 lines + M02 40 lines): order lines · revenue | 169,562 · $50,638,845.77 | L3 M10 walkthrough 3.1 |
| October 2026 target (40 stores × 7 categories) · Revenue $786,398.48 as % of it; September 2026 target · attainment | $823,556 · 95.49%; $1,236,548 · 93.23% | L3 M10 Pulse spec |
| Return Rate on the Return Date basis, Oct 2026 (returns dated Oct ÷ Oct order lines) · Sep 2026 | 9.31% (298 ÷ 3,201) · 7.81% (293 ÷ 3,750); Order Date basis Oct 2026 = 3.09% (M06 appendix) | L3 M10 Pulse spec, M06 |
| 2025 Target Revenue for West stores (Catherine's RLS row) | $2,120,542 | L3 M10 RLS matrix |
| Web sessions October 2026: sessions · conversions · attributed revenue | 12,143 · 770 (6.34%) · $158,587.93 | L3 M10 walkthrough 3.2 |
| Store attainment 2026 Jan–Oct by region (actual ÷ Jan–Oct targets) Online · Central · West · East · Mountain | 95.03 · 93.16 · 93.14 · 93.08 · 92.86 | L3 M10 Stores tab |
| Order lines with a promo code (share of all lines) | 50.09% | L3 M10 Products tab |
