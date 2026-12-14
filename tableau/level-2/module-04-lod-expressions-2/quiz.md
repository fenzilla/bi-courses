# Module 04 knowledge check: Level of Detail expressions II

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Explore and analyze data — create calculations, including LOD expressions; Connect to and transform data — the data model).

1. In `{FIXED [Subcategory] : MAX({FIXED [Subcategory], [Product Name] : SUM([Line Total])})}`, which part is evaluated first?
   - A. The outer FIXED on Subcategory
   - B. The MAX aggregation
   - C. The inner FIXED on Subcategory and Product Name
   - D. Whatever is on the view's shelves

2. True or false: `{FIXED [Store ID], YEAR([Order Date]) : SUM([Line Total])}` is invalid because a date part cannot be used as an LOD dimension.

3. **[TDA]** You show `AVG([Lines per Order])` where `Lines per Order = {FIXED [Order ID] : COUNT([Order Line ID])}` on an empty sheet and get 1.98 instead of the true average basket of 1.56. What is the cause?
   - A. COUNT should be COUNTD
   - B. The FIXED value repeats on every line, so AVG weights each order by its number of lines
   - C. Tableau caps AVG at two decimals
   - D. The extract is stale

4. Which expression gives the correct average lines per order on a single-mark sheet?
   - A. `AVG({FIXED [Order ID] : COUNT([Order Line ID])})`
   - B. `COUNT([Order Line ID]) / COUNTD([Order ID])`
   - C. `SUM([Lines per Order]) / COUNT([Order Line ID])`
   - D. `COUNTD([Order Line ID]) / COUNT([Order ID])`

5. **[TDA]** A bar chart of Water Sports subcategories has a Region filter (not in context) set to Online. `SUM([Line Total]) / SUM({FIXED [Category] : SUM([Line Total])})` on the Kayaks bar reads 10.57%, while `SUM([Line Total]) / SUM({EXCLUDE [Subcategory] : SUM([Line Total])})` reads 24.73%. Why do they differ?
   - A. EXCLUDE always returns a larger number than FIXED
   - B. FIXED is evaluated before dimension filters, so its denominator is all Water Sports; EXCLUDE is evaluated after, so its denominator is online Water Sports only
   - C. The FIXED expression is missing [Subcategory]
   - D. The Region filter is being ignored by both; the difference is rounding

6. Which single change makes the FIXED version in question 5 also read 24.73%?
   - A. Replace SUM with ATTR
   - B. Add Region to context (right-click the filter → Add to Context)
   - C. Convert the filter to a measure filter
   - D. Turn the bar chart into a text table

7. True or false: a table calculation such as `RUNNING_SUM(SUM([Line Total]))` can be placed inside a FIXED expression.

8. **[TDA]** Lena wants each customer's lifetime revenue as a value she can bin into bands and also use as a filter. Which approach is required?
   - A. A Percent of Total table calculation
   - B. `{INCLUDE [Customer ID] : SUM([Line Total])}`
   - C. `{FIXED [Customer ID] : SUM([Line Total])}`, because only FIXED produces a row-level value
   - D. `{EXCLUDE [Customer ID] : SUM([Line Total])}`

9. Which expression counts customers who ever bought Camping *and* ever bought Water Sports?
   - A. Filter Category to Camping and Water Sports and use COUNTD([Customer ID])
   - B. `COUNTD(IF [Category] = "Camping" AND [Category] = "Water Sports" THEN [Customer ID] END)`
   - C. `COUNTD(IF {FIXED [Customer ID] : SUM(IF [Category]="Camping" THEN 1 END)} > 0 AND {FIXED [Customer ID] : SUM(IF [Category]="Water Sports" THEN 1 END)} > 0 THEN [Customer ID] END)`
   - D. `{FIXED [Category] : COUNTD([Customer ID])}`

10. **[TDA]** In the Module 1 model (Sales and Returns as base tables sharing Products, Stores, Customers and Dates; Targets at store × category × month), `{FIXED [Customer ID] : SUM([Target Revenue])}` returns the same value for every customer. What is happening?
    - A. Targets has no relationship path to Customers, so the LOD is unrelated and returns one repeated value
    - B. SUM must be replaced by AVG for target fields
    - C. The LOD needs INCLUDE
    - D. The Customer ID field is a string in one table and a number in the other

11. True or false: a parameter can be referenced inside the braces of a FIXED expression, for example `{FIXED [Customer ID] : SUM(IF [Line Total] >= [CLV Threshold] / 10 THEN 1 END)}`.

12. **[TDA]** Which statement about LOD performance is correct?
    - A. INCLUDE and EXCLUDE are computed once and cached regardless of the view
    - B. FIXED is computed once per distinct key as a sub-query and joined back; INCLUDE and EXCLUDE are re-queried when the view changes; extracts make all of them faster
    - C. Nested LODs are free because Tableau merges them into one query
    - D. A FIXED on Order Line ID is the cheapest LOD because the key is unique

13. **Scenario.** Tomás builds `Share Who Ever Returned = COUNTD(IF [Ever Returned] THEN [Customer ID] END) / COUNTD([Customer ID])` and gets 39.5%. You build the same calculation and get 41.7%. Both workbooks use the same data. Explain the most likely cause and which number answers "what share of our buyers has ever returned something". (2–3 sentences)

14. **Scenario.** Priya's dashboard shows each store's revenue as a percent of its region using `SUM([Line Total]) / SUM({FIXED [Region] : SUM([Line Total])})`. When she filters the dashboard to 2025, the percentages within each region no longer add up to 100%. Explain why and give two different fixes, one keeping FIXED and one changing the keyword. (3–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | The inner LOD is computed first at Subcategory × Product Name and attached to every row; the outer MAX then runs over those row-level values per subcategory. |
| 2 | False | Date parts such as `YEAR([Order Date])` are legal LOD dimensions; the result here is one value per store-year. |
| 3 | B | A FIXED result is repeated on each row of its key, so averaging across sales lines weights a four-line order four times (1.98 vs 1.56). |
| 4 | B | Total lines divided by distinct orders: 169,502 / 108,695 = 1.56. A and C are row-weighted; D has the operands reversed. |
| 5 | B | Order of operations: context filters → FIXED → dimension filters → INCLUDE/EXCLUDE. The Region filter shrinks the EXCLUDE denominator ($8,479,866.43) but not the FIXED one ($19,838,886.94). |
| 6 | B | A context filter is applied before FIXED, so the FIXED total becomes online Water Sports and both expressions agree. |
| 7 | False | Table calculations run last in the order of operations and cannot appear inside an LOD; an LOD can, however, be used inside a table calculation. |
| 8 | C | Only FIXED yields a row-level value usable as a dimension, bin or filter; INCLUDE/EXCLUDE results are aggregated by the view and table calcs cannot be filtered on in that way. |
| 9 | C | Each FIXED flag tests, per customer across all their rows, whether any line matched; AND-ing them gives customers who did both (8,513). A counts "either"; B can never be true on one row; D counts customers per category. |
| 10 | A | Targets has no Customer ID and no path to Customers, so Tableau cannot split the measure by customer and returns the total ($57,267,737) for every key. |
| 11 | True | A parameter is a single constant at query time, so it is valid anywhere inside an LOD; changing it re-runs the LOD query. |
| 12 | B | FIXED is a one-time sub-query per key; INCLUDE/EXCLUDE depend on the view's level so they re-query; Hyper extracts materialise the sub-queries quickly. D is the most expensive key, not the cheapest. |
| 13 | — | Model answer: the two denominators use different copies of Customer ID. Tomás's `COUNTD([Customer ID])` comes from the Customers dimension table, which contributes all 24,000 customers including 1,274 who never bought (9,483 / 24,000 = 39.5%); yours comes from the Sales table and counts only buyers (9,483 / 22,726 = 41.7%). "Share of buyers" is 41.7%, so use the Sales table's field or state explicitly that the base is all customers. |
| 14 | — | Model answer: FIXED is evaluated before dimension filters, so the Region denominator stays all-years while the numerators are 2025 only, and the percentages fall short of 100%. Fix 1, keeping FIXED: make the Year filter a context filter so it runs before the LOD, or add `YEAR([Order Date])` to the FIXED dimension list. Fix 2, changing the keyword: use `{EXCLUDE [Store Name] : SUM([Line Total])}` as the denominator, which is evaluated after dimension filters and gives the region total for the filtered year. (A Percent of Total table calc computed along Store Name is a third valid option.) |
