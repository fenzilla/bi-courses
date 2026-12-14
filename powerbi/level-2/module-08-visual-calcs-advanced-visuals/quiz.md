# Module 08 knowledge check: Visual calculations and advanced visuals

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam.

1. A visual calculation is evaluated against which of the following?
   - A. The entire semantic model, like a measure
   - B. The visual's result (the visual matrix), after the visual's query returns
   - C. The Power Query output before load
   - D. Only the rows currently scrolled into view

2. True or false: a visual calculation created on one matrix can be referenced by a card visual on the same page.

3. **[PL-300]** You have a matrix with Year and Month on rows and `[Total Revenue]` in values. You need each month to show its share of the *year* total. Which visual calculation should you use?
   - A. `DIVIDE([Total Revenue], COLLAPSEALL([Total Revenue], ROWS))`
   - B. `DIVIDE([Total Revenue], COLLAPSE([Total Revenue], ROWS))`
   - C. `DIVIDE([Total Revenue], EXPAND([Total Revenue], ROWS, SUM))`
   - D. `DIVIDE([Total Revenue], LOOKUP([Total Revenue], ROWS, 2025))`

4. In `MOVINGAVERAGE([Total Revenue], 3)` on a monthly matrix, what does `3` mean?
   - A. Three months, regardless of what is on the axis
   - B. Three rows along the axis, including the current row
   - C. Three decimal places
   - D. The third level of the hierarchy

5. Which of these is a genuine limitation of visual calculations compared with measures?
   - A. They cannot use DIVIDE
   - B. They cannot be formatted as percentages
   - C. They cannot be tested in DAX Studio or reused on other visuals
   - D. They cannot reference measures

6. **Scenario.** Marcus wants to see which region, then store, then category contributed most to revenue, and he wants to choose the drill order himself in a meeting. Which visual do you recommend and how do you set it up? (2–3 sentences)

7. **[PL-300]** You add a key influencers visual with **Analyze** = `Sales[Was Returned]` and want to include a measure `[Average Discount]` in **Explain by**. The field is rejected. Why?
   - A. Key influencers never accepts measures
   - B. Measures are allowed in Explain by only when the Analyze field is continuous (numeric)
   - C. The measure must first be converted to a calculated column in Power Query
   - D. Was Returned has too many distinct values

8. True or false: anomaly detection in the Analytics pane works on a line chart that has a Legend field producing several series.

9. Which forecasting setting tells Power BI that Meridian's revenue pattern repeats every 12 months?
   - A. Confidence interval = 12
   - B. Forecast length = 12
   - C. Seasonality = 12 points
   - D. Ignore last = 12

10. **[PL-300]** You need every PDF export of a report to render all visuals, and the security team forbids visuals that call external services. Which custom visuals may you use?
    - A. Any AppSource visual
    - B. Only AppSource visuals marked Certified (or approved in the organizational visuals store)
    - C. Only visuals uploaded as .pbiviz files
    - D. Custom visuals cannot be exported to PDF at all

11. **[PL-300]** You want a matrix cell's background colour to come from a measure that returns `"#2E7D32"`, `"#F9A825"` or `"#C62828"`. In the conditional formatting dialog, which **Format style** do you choose?
    - A. Gradient
    - B. Rules
    - C. Field value
    - D. Data bars

12. **Scenario.** Lena asks for a title on the monthly revenue chart that reads "Monthly revenue — 2026" when 2026 is selected and "Monthly revenue — all years" when nothing is selected, plus a subtitle with the YoY %. Describe how you implement this. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | A visual calculation is DAX evaluated on the visual matrix (the visual's query result), not on the model. |
| 2 | False | Visual calculations belong to a single visual; to reuse the logic elsewhere you copy the visual or write a measure. |
| 3 | B | COLLAPSE evaluates one level up the rows hierarchy (Month → Year). COLLAPSEALL gives the grand total; EXPAND goes down a level; LOOKUP fetches a specific row. |
| 4 | B | The window size counts rows on the axis, so it is only "three months" because the axis is monthly. |
| 5 | C | Visual calculations are not reusable, are not exposed to DAX Studio or DAX query view, and are harder to document; they can use DIVIDE, reference measures and be formatted. |
| 6 | — | Model answer: a decomposition tree with **Analyze** = Total Revenue and **Explain by** = Region, StoreName, Category (and Brand). Marcus clicks + on any node to choose the next field or uses the High value AI split; you can lock the first level if the story must start with Region. |
| 7 | B | For a categorical target the visual fits a classification model and accepts only columns in Explain by; measures are allowed when the target is continuous. |
| 8 | False | Anomaly detection requires a single-series line chart with a date (time) axis; a legend producing multiple series disables it. |
| 9 | C | Seasonality is expressed in data points on the axis; 12 on a monthly axis means a yearly cycle. |
| 10 | B | Certified visuals are code-reviewed by Microsoft, make no external calls and render in PDF/PowerPoint exports and subscriptions; admins can enforce this with the tenant setting and the organizational visuals store. |
| 11 | C | Field value reads the colour (or icon) from a measure or column; Gradient and Rules compute it from thresholds. |
| 12 | — | Model answer: create text measures `Analytics Title = "Monthly revenue — " & SELECTEDVALUE(Dates[Year], "all years")` and `Analytics Subtitle = FORMAT([Revenue YoY %], "+0.0%;-0.0%") & " versus prior year"`, then in **Format → General → Title → Text** click **fx**, choose **Field value** and the measure; repeat for Subtitle. With 2026 selected the subtitle shows -9.0 % (reference YoY -8.96 %). |
