# Module 06 knowledge check: Filters, sorting and parameters

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Exploring and analyzing data; Understanding Tableau concepts).

1. You drag **Category** to the Filters shelf. Which four tabs does the Filter dialog show?
   - A. General, Wildcard, Condition, Top
   - B. Range, At least, At most, Special
   - C. Relative dates, Range of dates, Starting date, Ending date
   - D. List, Dropdown, Slider, Custom

2. **[TDS]** A worksheet has a **Top 10** filter on Product Name by SUM(Line Total) and an ordinary dimension filter **Region = Mountain**. Which products does the view show?
   - A. The 10 products with the highest revenue within the Mountain region
   - B. The 10 products with the highest revenue overall, showing only their Mountain revenue
   - C. All Mountain products, ranked 1 to 10
   - D. Nothing; Tableau reports a filter conflict

3. **[TDS]** Which action makes the Region filter in question 2 run *before* the Top N filter?
   - A. Right-click the Region pill → Add to Context
   - B. Right-click the Region pill → Show Filter
   - C. Move the Region pill above the Product Name pill on the Filters shelf
   - D. Change the Region filter card to Single Value (List)

4. True or false: a data source filter applies only to the worksheet that was active when you created it.

5. **[TDS]** Put these in the order Tableau applies them, first to last: (i) dimension filters, (ii) extract filters, (iii) context filters, (iv) measure filters, (v) data source filters.
   - A. ii, v, iii, i, iv
   - B. v, ii, iii, iv, i
   - C. ii, iii, v, i, iv
   - D. iii, ii, v, i, iv

6. You drop **Line Total** on the Filters shelf. Tableau first asks how to aggregate it. What is the difference between choosing **Sum** and **All values**?
   - A. None; both filter the total per mark
   - B. Sum filters each mark's total; All values tests every underlying row before aggregation
   - C. All values is faster because it skips aggregation
   - D. Sum can only be used with a Range of values

7. Priya wants the Region filter to appear on every worksheet she builds in future on the same data source. Which menu choice?
   - A. Apply to Worksheets → Only This Worksheet
   - B. Apply to Worksheets → Selected Worksheets
   - C. Apply to Worksheets → All Using This Data Source
   - D. Filter card menu → Only Relevant Values

8. True or false: a parameter can hold several selected values at the same time, like a multiple-values filter card.

9. **[TDS]** You create a parameter `Top N` (Integer, range 5–25) and show it. Moving the slider changes nothing in the view. What is the most likely reason?
   - A. Parameters only work on dashboards
   - B. The parameter's data type must be Float for a slider
   - C. Nothing in the view references the parameter yet, e.g. the Top filter still uses the constant 10
   - D. The parameter must be added to the Filters shelf

10. Which setting lets a parameter read its starting value from a field, such as the latest Order Date, each time the workbook opens?
    - A. Display format
    - B. Value when workbook opens
    - C. Allowable values → All
    - D. Show Parameter

11. **Scenario.** Marcus asks for a bar chart of Subcategory revenue "but keep each category's subcategories together, biggest first inside each category". Category and Subcategory are both on Rows. Which sort do you use and how? (2–3 sentences)

12. **Scenario.** Lena wants the category chart to show Revenue, Units or Gross Margin at her choice, with the chart title saying which. Describe the parameter, the calculation and the title step. (3–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | A | Dimension filters have General (tick list), Wildcard (text match), Condition (aggregate test) and Top (N or percent). B is the measure filter dialog, C the date dialog, D filter card display modes. |
| 2 | B | Top N is computed in the order-of-operations layer before dimension filters, so the overall top 10 is chosen first and then restricted to Mountain rows; fewer than 10 bars can appear. |
| 3 | A | Add to Context promotes the filter to a context filter (grey pill), which runs before Top N, sets and FIXED LODs. Pill position on the shelf has no effect on order. |
| 4 | False | Data source filters are set on the Data Source page and apply to every worksheet on that data source; they run before context filters. |
| 5 | A | Extract → data source → context → (sets, condition, Top N, FIXED) → dimension → measure → table calc filters. |
| 6 | B | Sum (any aggregation) filters marks by their aggregated value; All values filters individual rows before they are aggregated, which gives a different result. |
| 7 | C | All Using This Data Source applies to existing and future worksheets; Selected Worksheets is a one-time list; Only Relevant Values controls which members the card lists. |
| 8 | False | A parameter is a single-value variable. Use a filter (or a set) when several selections are needed. |
| 9 | C | A parameter does nothing on its own; a filter, calculation, reference line or Top N must reference it. The Top tab's N dropdown must be set to the parameter, not a number. |
| 10 | B | Dynamic parameters (2020.1+) use Value when workbook opens (and, for lists, When workbook opens) to read from a field on open or refresh. |
| 11 | — | Model answer: use a nested sort. Right-click the Subcategory pill on Rows → Sort..., set Sort By to Nested, Field Line Total, Sum, Descending. Nested ranks subcategories within each category rather than across the whole view; sort Category by field as well so the biggest category comes first. |
| 12 | — | Model answer: create a String parameter `Select Measure` with Allowable values List (Revenue, Units, Gross Margin) and show it. Create a calculated field `Selected Measure = CASE [Select Measure] WHEN "Revenue" THEN SUM([Line Total]) WHEN "Units" THEN SUM([Quantity]) ELSE [Gross Margin] END` and put it on Columns in place of SUM(Line Total); every branch must be an aggregate. Edit the sheet title and use Insert → Parameters.Select Measure followed by " by Category" so the title updates with the choice. |
