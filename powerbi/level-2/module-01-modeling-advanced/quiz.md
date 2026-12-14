# Module 01 knowledge check: Modeling II — multiple facts and tricky relationships

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domain: *Model the data*).

1. Meridian's model has Sales (order-line grain) and Returns (one row per return, each referring to one OrderLineID). What is the correct way to relate them?
   - A. Returns[OrderLineID] → Sales[OrderLineID], one-to-one
   - B. Returns[OrderLineID] → Sales[OrderLineID], many-to-one
   - C. Do not relate them; relate Returns to the same dimensions Sales uses
   - D. Merge Returns into Sales in Power Query

2. True or false: a dimension table used by several fact tables with the same keys and labels is called a *conformed* dimension.

3. **[PL-300]** Targets has one row per StoreID, Category and month. Products has 343 rows with a repeating Category column. You need a single Category slicer to filter both Sales and Targets with single-direction filtering and correct totals. What should you do?
   - A. Create a many-to-many relationship between Targets[Category] and Products[Category]
   - B. Create a Category table with DISTINCT ( Products[Category] ), then relate Products and Targets to it many-to-one
   - C. Set the Sales → Products relationship to Both
   - D. Add a Category column to Sales with RELATED and relate Targets to it

4. Which of the following is **not** a documented risk of setting cross-filter direction to Both?
   - A. Ambiguous filter paths once a second fact table is added
   - B. Slower queries because filters also flow through the fact table
   - C. Row-level security filters leaking into unrelated dimensions
   - D. The relationship can no longer be many-to-one

5. True or false: when a fact row's foreign key has no match in the dimension, a native many-to-many relationship shows the orphan rows under a (Blank) row just like a one-to-many relationship does.

6. **[PL-300]** A report shows Units On Hand from monthly inventory snapshots. The measure is SUM ( Inventory[UnitsOnHand] ). Month-level values are correct but year totals are far too high. What kind of measure is this, and where is the fix?
   - A. Non-additive; fix by removing the Dates relationship
   - B. Semi-additive; fix with a closing-balance pattern such as LASTNONBLANKVALUE
   - C. Additive; fix by setting the relationship to Both
   - D. Degenerate; fix by hiding the Year column

7. Which column in the Meridian model is the best example of a **degenerate dimension**?
   - A. Products[Category]
   - B. Sales[OrderID]
   - C. Stores[Region]
   - D. Dates[FiscalYear]

8. True or false: in a type 2 slowly changing dimension, changing a product's category overwrites the old value so that all historical sales report the new category.

9. **[PL-300]** Employees[ManagerID] refers to Employees[EmployeeID]. You need a drill-down hierarchy from CEO to associate. What should you create?
   - A. A many-to-one relationship from Employees[ManagerID] to Employees[EmployeeID]
   - B. A bidirectional relationship between Employees and Stores
   - C. Calculated columns using PATH, PATHLENGTH and PATHITEM, then a hierarchy on the level columns
   - D. A second Dates table

10. **[PL-300]** Sales has OrderDate and ShipDate, both related to Dates[Date]. Revenue by Ship Date must use the ShipDate relationship without changing the default behaviour of other measures. Which function do you use inside CALCULATE?
    - A. CROSSFILTER
    - B. USERELATIONSHIP
    - C. RELATED
    - D. TREATAS

11. **Scenario.** Tomás wants a Products slicer that lists only products that have ever been returned. A colleague proposes setting the Returns → Products relationship to Both. What do you recommend instead, and why? (2–3 sentences)

12. **Scenario.** Marcus notices that after you loaded Employees and related it to Stores, a table of StoreName by Employee Count shows a (Blank) store with 7 employees and asks you to filter it out. What do you tell him? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | Facts never relate to facts; the shared dimensions (Products, Stores, Customers, Dates) line the two facts up, and measures compare them. |
| 2 | True | Conformed dimensions are the hub of a multi-fact star; one Stores slicer filters Sales, Returns, Targets and Inventory. |
| 3 | B | A seven-row Category dimension gives both facts a many-to-one, single-direction path with referential integrity; A works but loses the blank row and performance, C and D do not give Targets a path. |
| 4 | D | Cardinality is independent of cross-filter direction; A, B and C are the three documented risks. |
| 5 | False | Native many-to-many relationships do not materialise the blank row; orphan rows silently drop from filtered visuals, which is a reason to prefer a bridge. |
| 6 | B | Units on hand adds across stores and products but not across time; the correct aggregation over a period is the last snapshot (Module 6). |
| 7 | B | OrderID is an identifier with no attributes of its own, so it stays in the fact table and is counted with DISTINCTCOUNT. |
| 8 | False | Type 2 adds a new row with validity dates and a new surrogate key, preserving history; overwriting is type 1. |
| 9 | C | A table cannot be related to itself; PATH flattens the ancestry into text and PATHITEM extracts one column per level. |
| 10 | B | USERELATIONSHIP activates the inactive ShipDate relationship for that CALCULATE only; CROSSFILTER changes direction, not which relationship is used. |
| 11 | — | Model answer: keep the relationship Single and either put the Return Count measure in the slicer's visual-level filters with "is not blank", or write a measure using CROSSFILTER. Setting Both affects every visual, slows queries and can create ambiguous paths or RLS leakage once more facts exist; the measure-level solution is scoped to the one visual that needs it. |
| 12 | — | Model answer: the (Blank) row is Power BI's virtual row for the seven head-office employees (CEO, VP, five regional managers) whose StoreID is empty; it is correct data, not an error. Rather than filter it away, label it in the table's description, or add a "Head office" row to Stores if the business wants a name for it. Filtering the blank row would make the total 248 and hide real people. |
