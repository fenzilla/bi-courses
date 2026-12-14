# Module 01 knowledge check: The Tableau data model deep dive

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Connect to and transform data; objective: create and manage the data model, relationships, joins and blends).

1. Which statement about the **logical layer** of the Data Source page is correct?
   - A. Tables are merged into one flat table when the data is read
   - B. Each table keeps its own grain, and Tableau joins only the tables a viz uses, at query time
   - C. It is where unions are defined
   - D. It only exists when you create an extract

2. True or false: In a relationship, Tableau aggregates each table to the level of detail of the view *before* matching them, which is why a relationship cannot multiply a measure.

3. **[TDA]** Sales (one row per order line) and Targets (one row per store, category and month) are in the same data source. You need SUM(Line Total) and SUM(Target Revenue) by Year in one view, both correct. Which approach?
   - A. Inner join Sales to Targets on Store ID, Category and the month of Order Date
   - B. Left join Targets to Sales
   - C. Relate both tables to shared dimension tables (Stores, Category, Dates) as separate base tables
   - D. Union Sales and Targets

4. In a multi-fact relationship model, a **base table** is:
   - A. The largest table in the model
   - B. Any table that has no incoming relationship (nothing points to it)
   - C. The table Tableau queries first
   - D. A dimension shared by every fact

5. True or false: In Tableau 2024.2 and later, a dimension table may be related to two base tables only if the two base tables are also related to each other.

6. **[TDA]** A view places **Subcategory** (from Products) on Rows and **SUM(Target Revenue)** on Text. Targets is related to Stores, Dates and a Category lookup table but not to Products. What does Tableau show?
   - A. Target Revenue broken down by Subcategory through Category
   - B. An error message stating the fields are unrelated
   - C. Target Revenue not broken down; the unrelated combination appears with an asterisk or blank
   - D. Each Subcategory repeated for every target row (a cross join)

7. You set the Sales → Stores relationship's referential integrity to **All records match**. What is the risk?
   - A. None; the setting only changes performance
   - B. Tableau may use inner joins, so Sales rows whose Store ID is missing from Stores disappear from views that use Stores
   - C. Tableau duplicates Sales rows for stores that appear twice
   - D. Extracts stop refreshing

8. Which statement about **context-aware joins** is correct?
   - A. Tableau joins every logical table in the model for every query
   - B. Tableau joins only the logical tables whose fields appear on the viz, in filters or on the Marks card
   - C. Context-aware joins only apply to context filters
   - D. They require a live database connection

9. **[TDA]** You have a certified published data source **Meridian Sales** on Tableau Cloud that you cannot edit, and a local spreadsheet of 2026 store budgets with one row per store and month. You need budget vs revenue by store on one sheet. Which approach?
   - A. Download the published data source, add the spreadsheet as a related table and republish under your name
   - B. Blend: keep Meridian Sales as the primary source and link the budget source on Store ID with the paperclip
   - C. Cross-database inner join inside the published data source
   - D. Paste the budget numbers into a parameter

10. In a data blend, a dimension dragged in from the **secondary** data source appears as ATTR with an asterisk in some cells. Why?
    - A. The secondary source is aggregated to the primary's level of detail; when a linking-field group contains more than one value, ATTR shows *
    - B. The paperclip link is turned off
    - C. Blends cannot show dimensions from the secondary source
    - D. The field has the wrong data type

11. **[TDA]** After relating `inventory_snapshots.csv` (one row per store, product and month-end) to Stores, Products and Dates, a text table of SUM(Units On Hand) for 2026 shows 1,810,662. The warehouse reports 134,219 units at 31 October 2026. Which diagnosis is correct?
    - A. The relationship duplicated rows; switch to a join
    - B. Units On Hand is semi-additive; the sum of ten month-end snapshots is meaningless and the last snapshot is the correct figure
    - C. The CSV must contain duplicate rows
    - D. Tableau needs an extract to aggregate snapshots

12. **Scenario.** Tomás asks for the return rate by category. Returns (12,937 rows) carries OrderLineID, ProductID, StoreID, CustomerID and ReturnDate. A colleague proposes a physical **inner join** of Sales to Returns on OrderLineID "so we only keep the rows we need". Explain in 2–3 sentences what that join would do to Sales (Count) and SUM(Line Total), and what you would do instead.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The logical layer holds relationships; tables keep their grain and Tableau builds the join per viz. Merging at read time and unions belong to the physical layer. |
| 2 | True | Each table is aggregated to the view's level of detail (often in its own subquery) and the aggregates are matched; there is no row multiplication. |
| 3 | C | Different grains agree only at a dimension. Either join repeats each target once per order line (98× inflation overall); a union is nonsense. |
| 4 | B | A base table is a root: no relationship points into it. A model can have several (Sales, Returns, Targets, Inventory). |
| 5 | False | Shared dimensions are the whole point of multi-fact relationships; base tables are *not* related to each other. The only rule is no cycles. |
| 6 | C | No relationship path from Products to Targets, so the measure is not split; Tableau marks the unrelated combination with * or blank rather than cross-joining or erroring. |
| 7 | B | "All records match" lets Tableau use inner joins, so unmatched Sales rows vanish from views that touch Stores. Keep "Some records match" unless the source guarantees integrity. |
| 8 | B | Only tables referenced by the viz (including filters and Marks card fields) are joined; unused dimension tables cost nothing. |
| 9 | B | The sources must stay separate and only an aggregate (SUM Budget) is needed, so a blend is the right tool; A breaks governance, C is not possible on a published source you cannot edit. |
| 10 | A | Secondary fields arrive aggregated; ATTR returns * when the group has more than one value. With the paperclip off you would see a single repeated total instead. |
| 11 | B | 147,320 rows are intact; 1,810,662 is Jan–Oct snapshots summed. Balances are not additive over time; the business figure is the last snapshot (LOD in Module 3). |
| 12 | — | Model answer: an inner join keeps only order lines that have a return, so Sales (Count) falls from 169,502 to 12,937 and SUM(Line Total) from $50,613,219.96 to $3,203,965.94; every unreturned sale disappears. (A left join would keep 169,502 here only because each line has at most one return.) Instead, relate Returns to Products, Stores, Customers and Dates as a second base table and compute `COUNT([Returns]) / COUNT([Sales])` by Category: Footwear 15.49%, Apparel 13.65%, overall 7.63%. |
