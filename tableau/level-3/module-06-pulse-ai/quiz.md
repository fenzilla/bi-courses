# Module 06 knowledge check: Tableau Pulse and AI

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Create content / Publish and manage content).

1. Which statement about Tableau Pulse's availability is correct?
   - A. Pulse runs on Tableau Cloud and Tableau Server 2024.2 or later
   - B. Pulse runs on Tableau Cloud only and must be enabled by a site admin
   - C. Pulse is a Tableau Desktop feature that publishes metrics to any site
   - D. Pulse requires the Tableau+ edition

2. In Pulse, what is the relationship between a **metric definition** and a **metric**?
   - A. They are the same object under two names
   - B. A definition is a template; each combination of adjustable-filter values a follower chooses becomes a metric with its own insights
   - C. A metric is the template; definitions are the individual insights it produces
   - D. A definition holds several measures; each measure is one metric

3. True or false: A single Pulse metric definition can carry two measures, for example Revenue and Margin %, so that one insight sentence compares both.

4. **[TDA]** Lena wants Pulse to track Margin % = (Revenue − Cost) ÷ Revenue. Which approach fits Pulse's design?
   - A. Define the metric on `Line Total` with aggregation Sum and add `Line Cost` as an adjustable metric filter
   - B. Use the advanced (calculation-based) definition with `(SUM([Line Total]) - SUM([Line Cost])) / SUM([Line Total])`, set the number format to percentage, and disable the Top contributors insight because contribution to a ratio is not additive
   - C. Define two metrics, Revenue and Cost, and let followers subtract them in the digest
   - D. Pulse cannot track ratios; build a dashboard instead

5. The Revenue goal in the lab is $1,104,374. Where does that number come from?
   - A. The 2025 average monthly revenue
   - B. The 2026 total target in `targets_monthly.csv`, $13,252,487, divided by 12
   - C. The highest month on record, July 2026
   - D. Pulse's default goal, the trailing 12-month average

6. A Pulse insight reads: "Year to date, Revenue is $10,757,140, 8.96% below the same period last year." The data ends on 31 October 2026. What is the correct verdict in the validation log?
   - A. Accept: 2026 revenue is $10,757,140.20 and 2025 revenue was $11,815,659.61
   - B. Reject: the denominator is full-year 2025; Jan–Oct 2025 was $9,504,432.82, so 2026 is 13.18% ahead
   - C. Annotate: the number is right but Pulse should have used fiscal years
   - D. Reject: 2026 revenue is actually $13,068,366.99

7. True or false: Tableau Agent is the renamed Einstein Copilot for Tableau, is available in Tableau Cloud web authoring, and requires the Tableau+ edition with generative AI enabled on the site.

8. Tableau Agent returns `WINDOW_SUM(SUM([Line Total]), -12, 0)` for "rolling 12-month revenue". At October 2026 this returns $13,748,062.63. Why?
   - A. Compute Using is set to Table (down)
   - B. The window −12 to 0 spans thirteen months; −11 to 0 gives the correct $13,068,366.99
   - C. WINDOW_SUM should be WINDOW_AVG
   - D. The data source is missing November 2026

9. **[TDA]** You select the Water Sports mark for July 2025 ($888,515.65) and run Explain Data. Which of the following does Explain Data analyze to produce its explanations?
   - A. Only the fields currently on the view's shelves
   - B. The underlying rows for the mark at the view's level of detail, including dimensions and measures that are not on the view, to propose extreme values, contributing dimensions, contributing measures and other things to look at
   - C. The published data source's description text, using a language model
   - D. The forecast model fitted to the time series

10. Explain Data reports that Meridian Portland (ME) has the lowest revenue because it has "fewer records than other stores." The most important thing to do before reporting this is:
    - A. Remove the store from the view as an outlier
    - B. Check why it has fewer records: it opened on 19 June 2025, and since opening it ranks 20 of 39 stores
    - C. Re-run Explain Data on the Store Name field instead of Store ID
    - D. Ask Tableau Agent whether the explanation is correct

11. **[TDA]** Sam asks whether Pulse digests could show a regional manager another region's revenue. Which answer is correct?
    - A. Yes, because digests are pre-rendered once per metric and sent to all followers
    - B. No: Pulse queries the published source as each follower, so permissions, data policies and row-level security apply to insights and digests
    - C. Only if the metric has no adjustable filters
    - D. Only when digests are delivered through Slack

12. **Scenario.** Dana asks for Tableau Pulse to deliver "revenue by region with a margin bridge showing price, volume and mix effects" every Monday. Which approach should you take and why? (2–3 sentences)

13. **Scenario.** Tomás wants a Return Rate metric. One analyst proposes the time dimension `Return Date`, another `Order Date`. January 2026 reads 17.35% on one basis and 9.77% on the other. Which would you recommend and how would you document the choice? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Pulse is a Tableau Cloud feature switched on under Settings → General; it is not available on Tableau Server and is included in Cloud, not gated behind Tableau+. |
| 2 | B | Define once; every distinct choice of adjustable filter values (Revenue, Revenue for Region = West …) is its own metric that can be followed and gets its own insights. |
| 3 | False | A definition carries one measure; Revenue and Margin % are two definitions that appear together only in the digest. |
| 4 | B | Ratios use the advanced, calculation-based definition; Top contributors is misleading for ratios because the parts do not add to the whole. |
| 5 | B | SUM(TargetRevenue) for 2026 = $13,252,487 (REFERENCE_NUMBERS target table) ÷ 12 = $1,104,373.92. |
| 6 | B | "Same period last year" must be Jan–Oct 2025 = $9,504,432.82; against that, 2026 is +13.18%. The 8.96% figure compares ten months to twelve. |
| 7 | True | Renamed from Einstein Copilot for Tableau in late 2024; Cloud web authoring (and Prep/Catalog); Tableau+ with generative AI enabled. Licence tiers change; verify on your site. |
| 8 | B | Offsets count periods inclusively: −12..0 is 13 marks, so October 2025 is added ($13,748,062.63 − $13,068,366.99 = $679,695.64, which is October 2025 revenue). |
| 9 | B | Explain Data is statistical and works on the mark's underlying rows, testing fields not on the view; it does not use a language model or the forecast. |
| 10 | B | Explain Data describes the data, not the cause. 814 lines and $242,526.19 reflect 17 months of trading from 2025-06-19; like-for-like it is the median store. |
| 11 | B | Pulse, Tableau Agent and Explain Data all query with the viewer's identity; the Module 1 data policy and RLS carry through. |
| 12 | — | Model answer: Pulse is the wrong tool for a multi-measure bridge: one measure per definition, adjustable filters only, no custom insight logic. Define Revenue and Margin % as Pulse metrics for the Monday digest, and build the price/volume/mix bridge as a dashboard (Level 2 executive dashboard) that the digest links to. |
| 13 | — | Model answer: Recommend `Order Date` so the rate means "returns of this month's orders" and ties to the Sales grain, accepting that the newest two months are understated until their returns arrive (October 2026 reads 3.09%). Document both numbers for January 2026 (17.35% Return Date basis vs 9.77% Order Date basis) and the reason (December orders returned in January) in the metrics spec under Known caveats, and disable Top contributors because it is a ratio. |
