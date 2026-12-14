# Module 03 knowledge check: Data preparation in Desktop

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Connecting to and preparing data; Understanding Tableau concepts).

1. Which icon in the Data pane tells you Tableau has assigned a **geographic role** to a field?
   - A. Abc
   - B. #
   - C. A globe
   - D. T/F

2. **[TDS]** You change the data type of a column from String to Number (decimal). Several values in the column were `N/A`. What happens to those values?
   - A. Tableau stops and asks you how to handle them
   - B. They become 0
   - C. They become null
   - D. The column stays a String until you remove them

3. True or false: a field's role (dimension or measure) and its mode (discrete or continuous) are independent, so a measure can be discrete and a dimension can be continuous.

4. A numeric identifier such as Product ID arrives under Measures. Dragging it to Rows shows a single value, SUM(Product ID). What is the recommended fix?
   - A. Change its data type to String
   - B. Right-click → Convert to Dimension
   - C. Create a bin on ProductID
   - D. Set its default aggregation to COUNT

5. **[TDS]** Lena wants `Unit Price` to appear as an average, not a sum, every time anyone drags it into a view, on every sheet. Which single setting achieves this?
   - A. Default Properties → Number Format
   - B. Default Properties → Aggregation
   - C. Right-click the pill on each sheet → Measure → Average
   - D. Create an alias "Average" on Unit Price

6. Which statement about **aliases** is correct?
   - A. Aliases change the stored value in the data source
   - B. Aliases can be applied to measures to rename their aggregates
   - C. Aliases rename the displayed members of a discrete dimension without changing the underlying data
   - D. Aliases are the same as renaming a field on the Data Source page

7. **[TDS]** Which structure lets a dashboard viewer click a plus sign on "Category" to reveal Subcategory, then Product Name?
   - A. A group
   - B. A set
   - C. A hierarchy
   - D. A bin

8. True or false: a group created from Brand (House vs Partner) will automatically place a brand added to the data next year into the correct bucket.

9. You create bins of size 50 on Unit Price. Which description of the resulting field is correct?
   - A. A continuous measure; the bar labelled 100 covers 100.00–149.99
   - B. A discrete dimension; the bar labelled 100 covers 100.00–149.99
   - C. A discrete dimension; the bar labelled 100 covers 50.01–100.00
   - D. A set with two members, In and Out

10. What is the difference between a **fixed set** and a **computed set**?
    - A. A fixed set holds measures; a computed set holds dimensions
    - B. A fixed set is a hand-picked list that does not change; a computed set applies a rule (condition or Top N) that is re-evaluated when the view runs
    - C. A fixed set can be used on Color; a computed set cannot
    - D. There is no difference; the terms are interchangeable

11. **Scenario.** Tomás emails you `products_export_raw.csv`. When you connect, the columns are named F1 to F12 and the real header names appear in the first data row. The `Color/Size` column holds values like `Forest Green / One Size`. Describe, in order, the two Data Source page features you would use and what each produces. (2–3 sentences)

12. **Scenario.** Lena's `store_budget_2026_wide.csv` has one row per store and twelve columns `Budget Jan` … `Budget Dec` (40 rows). She wants to plot Budget by Month on a line chart. Which Data Source page operation do you use, how many rows result, and what are the two fields Tableau creates? (2–3 sentences)

13. **Scenario.** The raw `Category` column contains `CAMPING`, `camping`, `Camping  ` and `Water Sports`. A colleague proposes `UPPER(LEFT([Category],1)) + LOWER(MID([Category],2))` as a "PROPER" substitute. Why is this not enough for Meridian's data, and what would you write instead? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | The globe icon marks a geographic role; Abc is string, # is number, T/F is Boolean. |
| 2 | C | Type conversion is silent: any value that cannot be parsed as a number becomes null. Count the nulls before trusting a SUM. |
| 3 | True | Role and mode are separate properties. Quantity can be a discrete measure (headers 1, 2, 3, 4); Order Date is a continuous dimension on a timeline. |
| 4 | B | Converting to a dimension stops aggregation while keeping numeric sort order; changing to String would sort IDs alphabetically. |
| 5 | B | Default Aggregation sets the aggregate Tableau applies when the field is dragged out. Number Format only changes display; aliases do not exist for measures. |
| 6 | C | An alias is a display label for a member; the stored value, filters and relationships are untouched. Renaming a field is a different operation. |
| 7 | C | Hierarchies show a + on pills and headers for drill-down. Groups merge members, sets divide In/Out, bins range a measure. |
| 8 | False | Groups are static member lists; a new member is ungrouped (or lands in Other if that option is on) until someone edits the group. A CASE calculation would apply a rule automatically. |
| 9 | B | Bins create a discrete dimension of equal-width ranges labelled by their lower edge. |
| 10 | B | Fixed = snapshot; computed = rule re-evaluated at query time (e.g. Top 10 by SUM(Line Total)). |
| 11 | — | Model answer: First tick **Use Data Interpreter** so Tableau skips the two junk rows and promotes line 3 to the header, giving 12 named columns and 361 rows. Then use **Custom Split** on Color/Size with separator " / " (All columns), producing two calculated fields that you rename Color and Size. |
| 12 | — | Model answer: Select the twelve Budget columns and choose **Pivot**. The result has 40 × 12 = 480 rows and two new fields, **Pivot Field Names** (the old headers, e.g. "Budget Jan") and **Pivot Field Values** (the numbers), which you rename Month and Budget; strip "Budget " with REPLACE or a Custom Split. |
| 13 | — | Model answer: It only capitalises the first character, so the two-word category becomes "Water sports" with a lower-case s, and it does not trim the trailing spaces unless wrapped in TRIM. Instead normalise with `UPPER(TRIM([Category]))` and map the seven known values with a CASE to their proper names (with an ELSE that flags anything unexpected), which yields exactly 7 members. |
