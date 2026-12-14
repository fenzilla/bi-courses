# Module 05 knowledge check: Core chart types

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Exploring and analyzing data).

1. Dana asks, "Which of our seven categories brings in the most revenue?" Which chart answers this most directly?
   - A. Pie chart of revenue by Category
   - B. Horizontal bar chart of SUM(Line Total) by Category, sorted descending
   - C. Line chart of revenue by Category over month
   - D. Packed bubbles sized by revenue

2. **[TDS]** You drag Order Date to Columns and Line Total to Rows. The view shows an unbroken axis running from January 2022 to October 2026 with 58 marks. Which field is on Columns?
   - A. Discrete YEAR(Order Date)
   - B. Discrete MONTH(Order Date)
   - C. Continuous MONTH(Order Date)
   - D. Discrete exact date

3. True or false: In a stacked bar chart, every segment can be compared accurately across bars because they all share the same baseline.

4. **[TDS]** You have SUM(Line Total) and SUM(Line Cost) on Rows and have chosen Dual Axis. Both measures are in dollars. What should you do so the two series are shown on an honest common scale?
   - A. Right-click the secondary axis and choose Synchronize Axis
   - B. Change the second measure to a Bar mark
   - C. Right-click the secondary axis and choose Show Header
   - D. Nothing; dual axes are always synchronized

5. After choosing Dual Axis, the Marks card shows three tabs: All, SUM(Line Total) and AGG(Margin %). You want bars for revenue and a line for margin. Where do you set this?
   - A. On the All tab, which applies to both
   - B. On each measure's own tab, independently
   - C. In Analysis → Stack Marks
   - D. Through Show Me only

6. True or false: Synchronizing the axes of a Revenue (dollars) and Margin % (fraction) dual-axis chart would make the Margin % line sit on the zero baseline and become unreadable.

7. **[TDS]** A scatter plot of SUM(Quantity) against Gross Margin shows a single mark. What is the simplest change that produces one mark per subcategory without changing the appearance of the marks?
   - A. Drag Subcategory to Color
   - B. Drag Subcategory to Detail
   - C. Drag Subcategory to Rows
   - D. Turn off Analysis → Aggregate Measures

8. Which pair correctly describes a highlight table?
   - A. Square marks; a measure on Color and the same measure on Label
   - B. Circle marks; a measure on Size
   - C. Line marks; a date on Columns
   - D. Pie marks; a measure on Angle

9. **[TDS]** Which chart type does Show Me require **exactly one** geographic dimension and **0 or 1** measure for?
   - A. Symbol map
   - B. Filled map
   - C. Treemap
   - D. Heat map

10. Meridian's Stores table has Latitude and Longitude columns. Which statement is correct?
    - A. Tableau ignores them; you must map by City
    - B. Assign them the Latitude and Longitude geographic roles, then use them on Rows and Columns like the generated fields
    - C. They can only be used if converted to text
    - D. They must be joined to Tableau's geocoding database first

11. **Scenario.** Marcus builds a symbol map of all 40 stores sized by SUM(Line Total) and sees one giant circle over Denver hiding the other Colorado stores. What is happening, and what should he do? (2–3 sentences)

12. **Scenario.** Lena wants to show how Online and Store share of revenue has changed from 2022 to 2026, and her first draft is five pie charts side by side. What would you suggest instead and why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The question is a ranking of a few categories; a sorted horizontal bar shows it exactly. Pies and bubbles compare angle and area poorly; a line answers a trend question. |
| 2 | C | A continuous (green) date value produces an axis with each month of each year as its own point: 58 months from 2022-01 to 2026-10. A discrete MONTH would give 12 headers with years combined. |
| 3 | False | Only the segment touching the axis has a common baseline; segments higher in the stack start at different heights, so they cannot be compared accurately across bars. |
| 4 | A | Revenue and cost share a unit, so the axes must be synchronized or each series is scaled independently and the gap between them is distorted. |
| 5 | B | After Dual Axis, each measure has its own Marks card tab, so mark type, color, size and label can be set independently; the All tab changes both at once. |
| 6 | True | Revenue reaches about $12M while Margin % is about 0.46; on a shared scale the percentage is indistinguishable from zero. Different units, independent axes. |
| 7 | B | Detail increases the level of detail of the view (one mark per subcategory) without encoding anything visually; Color would also split the marks but changes their appearance; Rows would create 35 separate rows. |
| 8 | A | A highlight table is a text table whose Square marks are coloured by the measure, with the measure also shown as a label so the number stays readable. |
| 9 | B | Show Me's filled map requires 1 geographic dimension and 0 or 1 measure (only Color can be encoded). The symbol map allows 0 to 2 measures (Size and Color). |
| 10 | B | Provided coordinates work once given the Latitude and Longitude geographic roles; they place marks exactly and skip geocoding entirely. |
| 11 | — | Model answer: The WEB (online) store has no physical location, so the Stores table carries Meridian's Denver head-office coordinates as a placeholder, and all $21.9M of online revenue is drawn as one mark there. He should filter WEB out (Channel = Store, or exclude WEB), leaving 39 physical stores; online revenue belongs in a separate view, not on a map. |
| 12 | — | Model answer: A stacked bar per year (or a 100% stacked bar / line of Online %) shows the share moving from 36.04% to 49.00% far more clearly than five pies, because readers compare lengths better than angles and the years line up on one axis. If a pie is required, one pie for the latest year is acceptable because it has only two parts. |

**Exam mapping:** Q2, Q4, Q7 and Q9 map to Tableau Desktop Specialist domain 2 (Exploring and analyzing data): creating charts, using dual axis and combination charts, understanding discrete vs continuous dates, and map requirements. Q10 touches domain 4 (Understanding Tableau concepts: geographic roles).
