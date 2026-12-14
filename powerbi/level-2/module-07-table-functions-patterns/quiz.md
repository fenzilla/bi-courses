# Module 07 knowledge check: DAX VI — table functions, calculation groups and field parameters

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (Model the data: create calculations with DAX; Visualize and analyze data: enhance reports for usability).

1. Which function builds a grouped table from the fact table, following relationships to dimension columns, and should be used for *grouping only*?
   - A. ADDCOLUMNS
   - B. SUMMARIZE
   - C. SELECTCOLUMNS
   - D. GENERATE

2. True or false: `SUMMARIZECOLUMNS` can be used inside a measure as long as it is wrapped in `COUNTROWS`.

3. **[PL-300]** You need a calculated table listing each product category with its total revenue and its share of all categories. Which expression is the recommended pattern?
   - A. `SUMMARIZE ( Sales, Products[Category], "Rev", [Total Revenue] )`
   - B. `ADDCOLUMNS ( VALUES ( Products[Category] ), "Rev", [Total Revenue], "Share", DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], ALL ( Products ) ) ) )`
   - C. `FILTER ( Products, [Total Revenue] > 0 )`
   - D. `CROSSJOIN ( VALUES ( Products[Category] ), VALUES ( Dates[Year] ) )`

4. What is the difference between `VALUES ( Products[Category] )` and `DISTINCT ( Products[Category] )`?
   - A. VALUES respects filter context; DISTINCT ignores it
   - B. DISTINCT returns a column; VALUES returns a table
   - C. VALUES may include the blank row the engine adds for unmatched foreign keys; DISTINCT never does
   - D. There is no difference

5. **Scenario.** Marcus wants a card that shows revenue for the regions he picks in a slicer, while the rest of the page keeps showing all-region totals. Which approach should you take and why? (2–3 sentences)

6. In `CALCULATE ( [Total Revenue], TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] ) )`, what does TREATAS do?
   - A. Creates a permanent relationship between Region Selector and Stores
   - B. Applies the selected Region Selector values as a filter on Stores[Region] for this CALCULATE only
   - C. Converts the Region column to text
   - D. Removes the filter on Stores[Region]

7. **[PL-300]** After you add a calculation group to a model, a report author drags `Sales[LineTotal]` into a card visual and receives an error. What is the cause?
   - A. Calculation groups require every column to be hidden
   - B. The card visual does not support calculation groups
   - C. The model's *Discourage implicit measures* property is now enabled; implicit aggregations of columns are blocked
   - D. LineTotal must first be marked as a date column

8. True or false: in a calculation item, `SELECTEDMEASURE ()` is a placeholder for whichever explicit measure the visual is evaluating, so one item can transform many measures.

9. Two calculation groups are on the same matrix: `Time Calculations` (YoY % item) and `Currency` (K item that divides by 1000). The YoY % cells show tiny values such as 0.0 %. What should you change?
   - A. Delete the Current item
   - B. Adjust the groups' Precedence so the scaling (K) is applied first, inside the ratio
   - C. Change the YoY % format string to "0.0000%"
   - D. Mark Dates as a date table

10. **[PL-300]** Dana wants one bar chart where she can switch the measure (Revenue, Gross Margin, Units Sold) *and* the axis (Category, Region, Brand). Which feature requires the least DAX and meets the need?
    - A. Two calculation groups
    - B. A what-if parameter with a SWITCH measure
    - C. Two field parameters (Modeling → New parameter → Fields)
    - D. Six bookmarks

11. **[PL-300]** A what-if parameter `Discount Scenario` was created with Minimum 0, Maximum 0.3, Increment 0.01. Which two objects did Power BI Desktop generate?
    - A. A calculated column and a relationship to Sales
    - B. A calculated table using `GENERATESERIES` and a measure using `SELECTEDVALUE`
    - C. A calculation group and a format string
    - D. A field parameter and a slicer only

12. **Scenario.** Lena's Module 6 pack has Revenue PY, Revenue YoY %, Revenue YTD, Revenue FYTD and Revenue Rolling 12M, and she now wants the same for Units Sold, Order Count and Return Count. You have built the `Time Calculations` group. Should you delete the five Module 6 measures? Give one reason to keep them and one situation where the group is clearly better. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | SUMMARIZE groups a table by columns reachable through relationships; adding expression columns inside it has surprising context rules, so add with ADDCOLUMNS instead. |
| 2 | False | SUMMARIZECOLUMNS cannot be evaluated inside a measure's filter context; it belongs in DAX query view and calculated tables. |
| 3 | B | ADDCOLUMNS over the distinct categories evaluates each measure per category through context transition; A is discouraged, C returns products, D returns category-year pairs with no measure. |
| 4 | C | Both respect filter context and return a one-column table; only VALUES includes the implicit blank row created for referential-integrity violations. |
| 5 | — | Model answer: create a disconnected `Region Selector` calculated table (`VALUES ( Stores[Region] )`) with no relationship, slice on it, and write `Revenue for Selected Regions` using `TREATAS ( VALUES ( 'Region Selector'[Region] ), Stores[Region] )`. Because no relationship exists, only measures that use TREATAS respond, so the other visuals keep showing all regions. |
| 6 | B | TREATAS applies the values of the source table as a filter on the target column(s) for the duration of the CALCULATE; it is a virtual relationship, nothing is created in the model. |
| 7 | C | Creating a calculation group sets *Discourage implicit measures* to Yes, because items can only transform explicit measures; use `[Total Revenue]`. |
| 8 | True | SELECTEDMEASURE () is replaced by the measure in the visual, so PY, YoY % and YTD items work for revenue, units, returns and any other explicit measure. |
| 9 | B | With two groups the higher-precedence group is applied first (innermost). Scaling must happen before the ratio is taken, otherwise the percentage itself is divided by 1000. |
| 10 | C | Field parameters swap which field a visual binds to, for measures and for columns, with no DAX beyond the generated NAMEOF table. Calculation groups cannot change the axis; a what-if is numeric; bookmarks need six visuals. |
| 11 | B | A what-if parameter is a disconnected table `GENERATESERIES ( 0, 0.3, 0.01 )` plus `SELECTEDVALUE ( ... , default )`; Desktop also adds a slicer, but the model objects are the table and the measure. |
| 12 | — | Model answer: keep them. Reasons to keep: KPI cards and conditional formatting need a single named measure; other DAX and existing report pages reference them by name; referencing an item from DAX hides logic in a string. The group is clearly better when the same variants must exist for many measures: five variants × four measures would be twenty measures, replaced by six items that also apply to any future measure. |
