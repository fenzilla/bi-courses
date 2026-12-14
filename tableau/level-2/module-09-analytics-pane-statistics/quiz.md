# Module 09 knowledge check: Analytics pane and statistics

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Explore and analyze data — apply analytics to a worksheet: reference lines, trend lines, forecasts, clusters, predictive functions).

1. A bar chart shows SUM(Line Total) for the 7 categories. You drag **Average Line** from the Analytics pane onto the **Table** target. What value does the line show?
   - A. The average order line value (about $299)
   - B. The average order value ($465.64)
   - C. The mean of the 7 category totals ($7,230,459.99)
   - D. The median category total ($5,172,548.28)

2. True or false: a Reference Line's **Value** can be set to a parameter, so the line moves when the user changes the parameter control.

3. **[TDA]** You want a box plot of order values by Category where each order is one mark. The view has Category on Columns and SUM(Order Value) on Rows, and shows one point per category. What is missing?
   - A. A trend line
   - B. Order ID on the Detail shelf (and an aggregation such as MIN instead of SUM)
   - C. A context filter on Category
   - D. Show Missing Values on the Category pill

4. In the Distribution Band dialog, which **Computation** draws lines at the values below which 25% and 75% of the marks fall?
   - A. Percentages 25, 75
   - B. Percentiles 25, 75
   - C. Quantiles 2
   - D. Standard Deviation −1, 1

5. **[TDA]** A linear trend line reports **p-value < 0.0001** and **R-Squared = 0.02** on 169,502 marks. Which statement is correct?
   - A. The relationship is strong because the p-value is tiny
   - B. The relationship is detectable but explains only 2% of the variation
   - C. There is no relationship because R-Squared is below 0.5
   - D. The small p-value proves that x causes y

6. Which trend model should you choose for a series that grows by a roughly constant percentage each year?
   - A. Linear
   - B. Logarithmic
   - C. Exponential
   - D. Polynomial, degree 8

7. **[TDA]** Your data ends on 31 October 2026 and October is complete. You add a Forecast with default options and it begins at October. Which option fixes this?
   - A. Seasonality → None
   - B. Forecast Length → Automatic
   - C. Source Data → Ignore Last → 0
   - D. Prediction Intervals → 99%

8. **[TDA]** You cluster 39 stores with k = 3 and the result looks right. Marcus wants the groups to stay fixed on his dashboard. What do you do?
   - A. Leave the Clusters pill on Color
   - B. Drag the Clusters pill into the Data pane to save it as a group, then rename it
   - C. Set Number of Clusters to Automatic
   - D. Add the Clusters pill to Filters

9. You write `MODEL_QUANTILE(0.5, SUM([Line Total]), [Square Feet])` and Tableau shows an error. Why?
   - A. 0.5 is not a valid quantile
   - B. The predictor must be aggregated, for example `ATTR([Square Feet])`
   - C. MODEL_QUANTILE needs at least two predictors
   - D. SUM cannot be used as a target

10. **Scenario.** Lena sees your Discount vs Margin scatter (35 subcategories, R-Squared 0.009, p = 0.59) and says: "So discounts have no effect on margin, we can discount freely." How do you respond? (2–3 sentences)

11. True or false: Explain Data tells you the business cause of a mark's value.

12. **Scenario.** Dana asks for the 6-month revenue forecast to be extended to 24 months on the executive dashboard, "since Tableau can do it." What should your answer include? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | Analytics pane objects are computed on the marks in the view; seven bars give the mean of seven totals, $50,613,219.96 ÷ 7. |
| 2 | True | The Value list in the Edit Reference Line dialog includes every parameter in the workbook; this is how target lines are made adjustable. |
| 3 | B | The box plot needs one mark per order, so Order ID goes on Detail; Order Value is a FIXED value repeated per line, so aggregate it with MIN or AVG, not SUM. |
| 4 | B | Percentiles are positions in the sorted marks; Percentages are relative to an anchor such as the average; Quantiles take a count of bins. |
| 5 | B | Large n makes almost any slope significant; R-Squared 0.02 means 2% of variance explained. Significance says nothing about size or causation. |
| 6 | C | Exponential fits ln(y) = a + bx, a straight line on a log scale, i.e. constant percentage growth. Degree 8 overfits. |
| 7 | C | Ignore Last defaults to 1 period because the last period is usually partial; set it to 0 when the last period is complete. |
| 8 | B | A live Clusters pill is recomputed whenever the view or data changes; saving it as a group freezes membership. |
| 9 | B | MODEL_ functions are table calculations over marks; every target and predictor expression must be aggregated (ATTR for dimension attributes). |
| 10 | — | Model answer: the result is *no evidence* of a linear relationship across subcategories, not proof of no effect. Discount rates only range from 6.94% to 7.61%, so the data cannot say what a 20% discount would do (extrapolation); and the fit is at subcategory level with 35 marks, not at order level. Recommend a controlled test or an order-level analysis before changing policy. |
| 11 | False | Explain Data finds statistical patterns in the rows behind a mark (extreme values, contributing dimensions and measures, record counts); it is descriptive, not causal. |
| 12 | — | Model answer: the model was fitted on 58 months, under five seasonal cycles; projecting 24 months is extrapolation and the prediction interval will widen until it is uninformative. Show the interval, not just the line, state the horizon and the data range, and recommend keeping the planning horizon at 6 to 12 months with a refresh each month. |

**Exam mapping:** Q3, Q5, Q7 and Q8 **[TDA]** map to the Tableau Certified Data Analyst domain *Explore and analyze data*: "Apply analytics to a worksheet" (reference lines, box plots, trend lines, forecasts, clusters) and "Use predictive modeling functions".
