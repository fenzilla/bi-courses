# Module 04 knowledge check: DAX III — CALCULATE and filter modifiers

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of that certification exam (objectives: *Model the data → Create model calculations by using DAX* and *Design and implement a data model → Configure a role-playing dimension / bidirectional cross-filtering*).

1. In what order does CALCULATE work?
   - A. Evaluate the expression, then apply the filter arguments to the result
   - B. Apply the filter arguments to the context, then evaluate each filter argument in the new context
   - C. Evaluate each filter argument in the original context, perform context transition if there is a row context, apply the filters (overwriting same-column filters), then evaluate the expression
   - D. Evaluate the filter arguments one after another, each seeing the previous one's result

2. True or false: `CALCULATE ( [Total Revenue], Products[Category] = "Water Sports" )` placed on the Camping row of a matrix by Category returns BLANK, because Camping and Water Sports do not overlap.

3. **[PL-300]** You write `CALCULATE ( [Total Revenue], [Total Revenue] > 1000000 )` and receive an error. What is the cause?
   - A. Measures cannot be used as the first argument of CALCULATE
   - B. A boolean filter argument may compare only a single column with constants; it cannot reference a measure. Use `FILTER ( ALL ( Products ), [Total Revenue] > 1000000 )` instead
   - C. The comparison must be written with `>=`
   - D. CALCULATE needs at least two filter arguments

4. A boolean filter argument `Stores[Channel] = "Online"` is shorthand for which expression?
   - A. `FILTER ( Stores, Stores[Channel] = "Online" )`
   - B. `FILTER ( VALUES ( Stores[Channel] ), Stores[Channel] = "Online" )`
   - C. `FILTER ( ALL ( Stores[Channel] ), Stores[Channel] = "Online" )`
   - D. `KEEPFILTERS ( Stores[Channel] = "Online" )`

5. **[PL-300]** A matrix has `Products[Category]` on rows and a slicer on `Stores[Channel]`. Marcus wants a measure that shows each category's share of **total company revenue** (Water Sports = 39.20%) even when the slicer is set to Online. Which denominator should you use?
   - A. `CALCULATE ( [Total Revenue], ALL ( Products[Category] ) )`
   - B. `CALCULATE ( [Total Revenue], ALLSELECTED () )`
   - C. `CALCULATE ( [Total Revenue], REMOVEFILTERS () )`
   - D. `CALCULATE ( [Total Revenue], VALUES ( Products[Category] ) )`

6. True or false: Inside a single CALCULATE, two filter arguments on the same column (`Products[Category] = "Water Sports"` and `Products[Category] = "Camping"`) are combined with OR, so the measure returns the sum of both categories.

7. Which statement about ALLSELECTED is correct?
   - A. It removes every filter in the model, like REMOVEFILTERS ()
   - B. It removes the filters added by the visual itself and keeps slicers and page filters, which is why it gives "visual total" semantics; in a calculated column it behaves like ALL
   - C. It is safe to use inside SUMX because iterators do not change its behaviour
   - D. It can only be used as a table function, never as a CALCULATE modifier

8. **[PL-300]** The model has an active relationship `Sales[OrderDate] → Dates[Date]` and an inactive relationship `Sales[ShipDate] → Dates[Date]`. Priya needs online revenue by the month goods shipped, while all existing measures must keep using order date. What should you do?
   - A. Make the ShipDate relationship active; Power BI will keep the OrderDate relationship active as well
   - B. Create a second Dates table for ShipDate
   - C. Create a measure `Revenue by Ship Date = CALCULATE ( [Total Revenue], USERELATIONSHIP ( Sales[ShipDate], Dates[Date] ) )`
   - D. Create a measure using `CROSSFILTER ( Sales[ShipDate], Dates[Date], Both )`

9. In the Meridian model, `Targets` relates to the `Category` table and `Products` relates to `Category` (one Category, many Products, single direction). A matrix with `Products[Category]` on rows shows the same `Target Revenue` ($57,267,737.00) on every row. Which measure fixes it without changing the model?
   - A. `CALCULATE ( [Target Revenue], ALL ( Products ) )`
   - B. `CALCULATE ( [Target Revenue], CROSSFILTER ( Products[Category], 'Category'[Category], Both ) )`
   - C. `CALCULATE ( [Target Revenue], USERELATIONSHIP ( Products[Category], 'Category'[Category] ) )`
   - D. `CALCULATE ( [Target Revenue], KEEPFILTERS ( Products[Category] ) )`

10. True or false: `KEEPFILTERS ( Products[Category] = "Water Sports" )` makes CALCULATE intersect the new filter with any existing filter on `Products[Category]` instead of replacing it, so with a Category slicer set to Camping the measure returns BLANK.

11. **[PL-300]** `Category Rank = RANKX ( VALUES ( Products[Category] ), [Total Revenue] )` returns 1 on every row of a matrix by Category. How should you fix it?
    - A. Add `, , , DESC` as the sort argument
    - B. Replace `VALUES ( Products[Category] )` with `ALL ( Products[Category] )` so every category is in the ranking table
    - C. Convert the measure to a calculated column on Products
    - D. Wrap `[Total Revenue]` in `CALCULATE`

12. Which expression returns the revenue of the ten highest-revenue products?
    - A. `TOPN ( 10, ALL ( Products ), [Total Revenue] )`
    - B. `CALCULATE ( [Total Revenue], TOPN ( 10, ALL ( Products ), [Total Revenue] ) )`
    - C. `RANKX ( ALL ( Products ), [Total Revenue] ) <= 10`
    - D. `CALCULATE ( [Total Revenue], Products[Rank] <= 10 )` where Rank does not exist

13. **Scenario.** Lena builds a matrix with `Stores[Region]` on rows and a slicer on `Stores[Channel]` set to Store. She has two measures: one divides `[Total Revenue]` by `CALCULATE ( [Total Revenue], ALL ( Stores[Region] ) )`, the other by `CALCULATE ( [Total Revenue], ALL ( Stores ) )`. West reads 32.11% in one and 18.22% in the other. Explain which is which and why. (2–3 sentences)

14. **[PL-300] Scenario.** Marcus asks for a card that always shows Water Sports revenue as a fixed reference, and a second card that shows Water Sports revenue only when the Category slicer includes Water Sports and is blank otherwise. Which CALCULATE pattern do you use for each, and what is the difference in how the filter is applied? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | Filter arguments are evaluated in the original filter context and do not see each other; context transition happens next; then filters are applied, replacing existing filters on the same column and adding new ones; finally the expression runs. |
| 2 | False | A plain filter argument on an already-filtered column replaces the existing filter, so the Camping row shows Water Sports revenue, $19,838,886.94. Only KEEPFILTERS would give BLANK. |
| 3 | B | Boolean filter arguments are sugar for `FILTER ( ALL ( column ), condition )` and are restricted to a single column compared with constants; a measure requires an explicit FILTER over a table. |
| 4 | C | The boolean form removes existing filters on that one column (`ALL`) and applies the condition; `FILTER ( Stores, ... )` and `VALUES` would keep the current filter, which is not what the shorthand does. |
| 5 | C | 39.20% is Water Sports ÷ all company revenue, so every filter, including the Channel slicer, must go. `ALL ( Products[Category] )` keeps the slicer and gives the share of online revenue (42.74%); `ALLSELECTED` keeps the slicer too; `VALUES` returns 100%. |
| 6 | False | Filter arguments inside one CALCULATE are intersected (AND). No category is both Water Sports and Camping, so the result is BLANK. To get both, use `Products[Category] IN { "Water Sports", "Camping" }`. |
| 7 | B | ALLSELECTED restores the filter context of the outermost iteration (the "shadow" context). In a visual that is the visual's own filters removed; in a calculated column there is nothing to restore, so it acts like ALL; inside iterators it changes meaning. |
| 8 | C | USERELATIONSHIP activates the inactive relationship for one CALCULATE only. Two active relationships between the same tables are not allowed (A); a second Dates table works but duplicates the model (B); CROSSFILTER changes direction, not which relationship is active (D). |
| 9 | B | The filter sits on Products and cannot travel to the one side (Category) through a single-direction relationship. CROSSFILTER Both makes that relationship bidirectional for this measure so Targets is filtered. USERELATIONSHIP needs an inactive relationship; ALL ( Products ) removes the filter rather than propagating it. |
| 10 | True | KEEPFILTERS changes "replace" into "intersect". Camping ∩ Water Sports is empty, so BLANK; when the slicer includes Water Sports the two measures agree at $19,838,886.94. |
| 11 | B | In a Category row, `VALUES ( Products[Category] )` contains only that category, so it is ranked alone. `ALL ( Products[Category] )` brings back all seven categories; Water Sports ranks 1 and Accessories 7. |
| 12 | B | TOPN returns a table of the ten rows; on its own (A) it is not a scalar. Passing it as a filter argument to CALCULATE filters Products to those ten rows, giving $6,881,731.20. |
| 13 | — | Model answer: 32.11% comes from `ALL ( Stores[Region] )`: it removes only the Region row filter and keeps the Channel = Store slicer, so the denominator is store revenue $28,727,011.13 and West is 9,223,765.26 ÷ 28,727,011.13. 18.22% comes from `ALL ( Stores )`: it removes every filter on every Stores column, Channel included, so the denominator is company revenue $50,613,219.96. Name the column when you want the other filters on the same table to survive. |
| 14 | — | Model answer: the fixed card uses a plain filter argument, `CALCULATE ( [Total Revenue], Products[Category] = "Water Sports" )`, which replaces any existing Category filter so it always returns $19,838,886.94. The context-aware card wraps the same argument in KEEPFILTERS, `CALCULATE ( [Total Revenue], KEEPFILTERS ( Products[Category] = "Water Sports" ) )`, which intersects it with the slicer's filter: Water Sports selected gives $19,838,886.94, anything that excludes it gives BLANK. The difference is overwrite versus intersect. |
