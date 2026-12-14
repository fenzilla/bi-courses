# Module 08 knowledge check: Core visuals

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 "Visualize and analyze the data" domain.

1. Dana asks, "Which of our seven categories brings in the most revenue?" Which visual is the best first choice?
   - A. Pie chart of Total Revenue by Category
   - B. Clustered bar chart of Total Revenue by Category, sorted descending
   - C. Line chart of Total Revenue by Category
   - D. Card showing Total Revenue

2. True or false: a line chart is a good choice for showing the share each brand contributes to total revenue.

3. **[PL-300]** You put `Dates[Year]`, `Dates[Quarter]` and `Dates[MonthName]` on the X-axis of a line chart. The chart shows five points. Which header control shows all 58 months while keeping the year and quarter labels?
   - A. Drill down (single down arrow) on one point
   - B. Go to the next level in the hierarchy (double down arrow)
   - C. Expand all down one level in the hierarchy (forked arrow), clicked twice
   - D. Drill up

4. Which statement about the **Line and clustered column chart** is correct?
   - A. It needs two date fields, one per series
   - B. The columns and the line can use different y-axes, so measures on different scales share one chart
   - C. It is only available as a custom visual from AppSource
   - D. It cannot show more than one measure

5. True or false: in a **matrix**, turning **Stepped layout** off places each level of the row hierarchy in its own column.

6. Marcus wants a Year filter that shows one line, lets him pick exactly one year, and takes little space. Which slicer configuration?
   - A. List style, multi-select
   - B. Between style on `Dates[Date]`
   - C. Dropdown style, Single select on
   - D. Relative date style, "This year"

7. **[PL-300]** A bubble map built from `Stores[City]` shows a single Portland bubble, but Meridian has a Portland store in Oregon and another in Maine. Which action most reliably fixes it?
   - A. Set the City column's Data category to City and add State above City in the Location well
   - B. Switch to a Filled map and enlarge the bubbles
   - C. Rename the city value in Power Query and refresh
   - D. Add Total Revenue to the Tooltips well

8. In the Format pane, where do you find **Title**, **Effects** (background, border) and **Alt text** for any visual?
   - A. The Visual tab
   - B. The General tab
   - C. The Analytics tab
   - D. The Data pane

9. True or false: **Data bars** conditional formatting is available on a clustered bar chart's bars.

10. **[PL-300]** You need a bar chart that always shows the ten products with the highest Total Revenue, even after new data is loaded, while the other visuals on the page keep showing all products. What do you configure?
    - A. A page-level Basic filter on ProductName with ten products ticked
    - B. A visual-level Advanced filter: Total Revenue is greater than 600,000
    - C. A visual-level Top N filter on ProductName, Top 10, By value Total Revenue
    - D. A report-level Relative date filter

11. **Scenario.** Lena, the Finance Controller, asks for "margin by category and subcategory for each year, with a total per category and the grand total, and I want to see at a glance which cells have low margins." Which visual and which formatting feature do you use, and why? (2–3 sentences)

12. **Scenario.** Priya sends a mock-up for the Overview page: a pie chart of monthly revenue with 58 slices, a legend listing every month, and no title. Name two problems with this design, state the visual you would use instead, and list two Format pane settings you would apply. (3–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | "Which is biggest" is a comparison question; horizontal bars with word labels, sorted, rank seven categories instantly. A pie makes 11.01% vs 10.22% indistinguishable. |
| 2 | False | Share of a whole is a part-to-whole question (stacked bar, donut with ≤8 slices); a line chart is for trends over time. |
| 3 | C | Expand all down one level keeps parent labels (2022 Qtr 1 Jan); clicking it twice goes Year → Quarter → Month. Drill down on one point shows only that year's children; the double arrow drops the parent labels. |
| 4 | B | The combo chart's reason to exist is a secondary y-axis: columns (e.g. Units Sold) on the left scale, line (e.g. Margin %) on the right. It is a built-in visual and takes several measures. |
| 5 | True | Stepped layout (the default) indents child rows under the parent in one column; turning it off gives a tabular layout with one column per level. |
| 6 | C | Dropdown collapses to one line and Single select forces exactly one value. Between is a range on a date; List takes space; Relative date cannot pick an arbitrary past year. |
| 7 | A | Data categories tell the geocoder what the column is, and State above City in the Location hierarchy separates the two Portlands. Renaming data breaks tables and slicers; a filled map cannot plot cities. |
| 8 | B | The General tab is identical on every visual (Properties, Title, Effects, Header icons, Tooltips, Alt text). The Visual tab holds type-specific settings such as axes and data labels. |
| 9 | False | Data bars, icons and web URL are cell elements for tables and matrices. Bars and columns support conditional *color* only (Bars/Columns → Colors → fx). |
| 10 | C | Visual scope leaves the rest of the page alone; Top N ranks by a measure and so updates itself. A ticked list or a fixed threshold goes stale, and page/report scopes would filter everything. |
| 11 | — | Model answer: a **matrix** with Category > Subcategory on Rows, Year on Columns, Margin % (and Total Revenue) in Values, with Row subtotals and Column subtotals on, because only a matrix pivots a field across columns and gives per-level subtotals plus a grand total. Apply **conditional formatting → Background color** (gradient) on Margin % via Cell elements so low-margin cells show as a darker or warning color at a glance. |
| 12 | — | Model answer: a pie with 58 slices cannot show time order or let the eye compare slice sizes, and a 58-item legend is unreadable; also the missing title means the reader does not know what is shown. Use a **line chart** of Total Revenue by month (the Calendar hierarchy expanded to Month). In the Format pane, turn on a plain-English **Title** under General, set Y-axis **Display units** to Millions, turn the **Legend** off for the single series, and lighten or remove **Gridlines**. |
