# Field comments for Meridian Sales (Certified)

Part A, step A2. In Tableau Desktop, right-click the field → **Default Properties → Comment…**, paste the text, **OK**. Comments appear as a tooltip when an author hovers the field in the Data pane, in Desktop and in web authoring, and they travel with the published data source.

Keep each comment to the same four facts: what it is, its grain, how it is calculated or sourced, and a caveat if there is one.

| # | Field (table) | Comment |
|---|---|---|
| 1 | Line Total (Sales) | Revenue for one order line: Quantity × Unit Price × (1 − Discount), rounded to the cent. Grain: order line. Source: sales_monthly union. Grand total $50,613,219.96. Renamed Revenue from revision 2. |
| 2 | Line Cost (Sales) | Cost of goods for the line: Quantity × product Unit Cost at time of sale. Use SUM(Line Total) − SUM(Line Cost) for margin; never average it. |
| 3 | Quantity (Sales) | Units sold on the line. Grand total 210,224. |
| 4 | Unit Price (Sales) | List price at time of sale, per unit, before discount. Default aggregation is Average; to get revenue per unit use SUM(Line Total)/SUM(Quantity) = $240.76. |
| 5 | Discount (Sales) | Line discount as a fraction, 0 to 0.30 in steps of 0.05. Average line discount 7.29%. Default aggregation Average. |
| 6 | Order Date (Sales) | Date the order was placed. Drives all time analysis, the Dates relationship and the incremental refresh (new rows are identified by this column). Range 2022-01-01 to 2026-10-31. |
| 7 | Ship Date (Sales) | Equals Order Date for store sales; 0–7 days later for WEB. Use for fulfilment analysis only. |
| 8 | Order ID (Sales) | Sales order; 1–4 lines per order. COUNTD = 108,695 orders. Hidden from the Data pane; use Orders calc. |
| 9 | Order Line ID (Sales) | Primary key of Sales (Order ID + line number). COUNT = 169,502. Joins Returns 1:1. |
| 10 | Promo Code (Sales) | Blank or SPRING10, SUMMER15, FALL10, BF25, LOYAL5. Blank means no promotion; 50.09% of lines carry a code. |
| 11 | Category (Products) | Seven product categories. Water Sports is 39.2% of revenue. Targets relate to Category through the Category bridge table. |
| 12 | Region (Stores) | Store region: West, Mountain, Central, East, or Online for the WEB store. Row-level security filters on this field. Customers also have a Region: that is where the customer lives, not where they bought. |
| 13 | Store Name (Stores) | "Meridian {City}"; the web store is meridianoutfitters.com. 39 physical stores + WEB. |
| 14 | Target Revenue (Targets) | Monthly revenue target per store × category. Grain differs from Sales: always compare SUM to SUM. Includes Nov–Dec 2026 with no actuals. Total $57,267,737. |
| 15 | Refund Amount (Returns) | Refund paid for a returned line. One Returns row per returned order line (12,937). Total $2,828,135.51. Refund % of revenue = 5.59% overall. |
