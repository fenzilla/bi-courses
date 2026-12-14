# Module 09 knowledge check: Copilot and AI in Power BI

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** or **[DP-600]** are written in the style of that certification exam (PL-300: *Model the data* and *Manage and secure Power BI*; DP-600: *Implement and manage an analytics solution*).

1. **[DP-600]** A workspace on a Premium Per User licence hosts the Meridian semantic model. Users report that Copilot is unavailable in reports built on it. What should you do?
   - A. Enable the "Users can use Copilot" tenant setting; PPU then supports Copilot
   - B. Move the workspace to a Fabric capacity of F2 or higher (or a P1+ capacity) and confirm the Copilot tenant setting is on
   - C. Add descriptions to every measure
   - D. Install the latest Power BI Desktop

2. True or false: Copilot reads the rows of your fact tables to decide which columns to use in a DAX query.

3. Which of the following is **not** part of the "Prep data for AI" feature in Power BI Desktop?
   - A. Simplify the data schema (choose the tables and columns Copilot sees)
   - B. Verified answers
   - C. AI instructions
   - D. Incremental refresh policy

4. Where do you set synonyms such as "turnover" for the `Total Revenue` measure?
   - A. In the measure's DAX using the `SYNONYM()` function
   - B. Model view → select the measure → Properties → Synonyms (stored in the linguistic schema)
   - C. Only in a Tabular Editor C# script via `m.Synonyms`
   - D. In the Service under Workspace settings → Copilot

5. **[PL-300]** Copilot generates this measure for "year-over-year revenue growth":
   `DIVIDE ( [Total Revenue] - CALCULATE ( [Total Revenue], DATEADD ( Dates[Date], -1, YEAR ) ), CALCULATE ( [Total Revenue], ALL ( Dates ) ) )`
   For 2025 it returns 2.67%. The reference value is 12.90%. What is wrong?
   - A. `DATEADD` should be `SAMEPERIODLASTYEAR`; the two functions give different results here
   - B. The denominator removes all date filters, so the measure divides by five years of revenue instead of the prior year
   - C. `DIVIDE` returns a blank for 2022, so every later year is wrong
   - D. Nothing; 2.67% is correct and the reference is wrong

6. True or false: a measure that returns the correct value for every category row and 100% in the total row is guaranteed to be correct when you add `Dates[Year]` to the rows as well.

7. Asked for "customer cohorts by first-order year", Copilot returns `DISTINCTCOUNT ( Sales[CustomerID] )` placed against `Dates[Year]`, which shows 15,233 for 2025. The true 2025 cohort is 1,892. Which failure mode is this, and what fixes it?
   - A. Hallucinated column; delete the measure
   - B. Wrong filter context: the measure counts customers who ordered in the year, not whose first order was in the year; use `Customers[First Order Year]` (or compute the first order date) as the cohort
   - C. Wrong total; add `ALL ( Customers )` to the denominator
   - D. Hard-coded time; remove `TODAY()`

8. Which prompt is most likely to produce a reviewable, correct result in the DAX query view?
   - A. "Show me how we're doing on returns"
   - B. "Return rate"
   - C. "Create a measure 'Return Rate %' = COUNTROWS(Returns) ÷ COUNTROWS(Sales). Returns relate to Dates via ReturnDate. Then give a query evaluating it for 2025 so I can compare to 7.51%."
   - D. "Write the best DAX for return rate using whatever tables you think are appropriate"

9. **Scenario.** Copilot generates a Returns page with ten visuals including a six-slice pie chart titled "Count of ReturnID by Reason", a daily line chart over five years, and a 343-row product table. Tomás likes it because "the AI made it". Using the Level 1 Module 10 checklist, what do you tell him and what do you do with the page? (2–3 sentences)

10. In a Fabric notebook, which call classifies a text column into exactly the six return reasons and cannot return any other label?
   - A. `df["ComplaintText"].ai.analyze_sentiment()`
   - B. `df["ComplaintText"].ai.classify("Wrong size", "Changed mind", "Defective", "Not as described", "Arrived late", "Duplicate order")`
   - C. `df["ComplaintText"].ai.generate_response("What is the return reason?")`
   - D. `df["ComplaintText"].ai.summarize()`

11. **[DP-600]** Sam wants to know who used Copilot last month and what it cost. Where does he look?
   - A. The Copilot pane's history tab and the Pro licence report
   - B. The unified audit log / activity events (Copilot interactions are logged) and the Fabric Capacity Metrics app (CU consumption by workload)
   - C. The semantic model's refresh history
   - D. The lineage view in the workspace

12. **Scenario.** The Fabric data agent answers "What was revenue in FY2026?" with $10,757,140.20. Lena says the fiscal year figure is $12,961,664.15. Explain what the agent did, what you add to fix it, and how you would stop the same error reaching Dana through Copilot in a report. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Copilot requires Fabric F2+ or Premium P1+ capacity; Pro and PPU do not qualify, and the tenant setting must also be on. Descriptions improve quality but do not enable the feature. |
| 2 | False | Copilot reasons over metadata (names, descriptions, synonyms, relationships, measure DAX); it then runs the generated DAX against your data under your permissions. |
| 3 | D | Prep data for AI has three parts: simplify the data schema (the AI data schema), verified answers and AI instructions. Incremental refresh is unrelated. |
| 4 | B | Synonyms live in the linguistic (Q&A) schema and are edited in Model view under Properties for the selected object; there is no DAX function and TE2 scripts cannot set them. |
| 5 | B | `ALL ( Dates )` in the denominator turns a growth rate into a share of all-years revenue: (11,815,659.61 − 10,465,846.94) ÷ 50,613,219.96 = 2.67%. `DATEADD(-1, YEAR)` and `SAMEPERIODLASTYEAR` are equivalent here. |
| 6 | False | A share measure's denominator may remove the Category filter but not the Year filter (or vice versa); adding a second dimension can change totals. The review order says to test a second dimension explicitly. |
| 7 | B | Counting distinct customers by order year is not a cohort. The first-order date must define the cohort; the correct 2025 value is 1,892 and 1,141 of them bought again in 2026. |
| 8 | C | It names the measure, defines the ratio, states the relevant relationship and asks for a test query against a known reference value. |
| 9 | — | Model answer: The checklist fails this page on visual count (>8), chart choice (a six-slice pie cannot be compared; a daily line over five years is noise; a 343-row table is not a visual), and titles (field names, not findings). Treat the draft as a wireframe: verify its totals (12,937 returns, $2,828,135.51 refunds), then rebuild with sorted bars from zero, monthly trend, four KPI cards using the model's measures, and insight titles such as "Wrong size causes 34.8% of returns". |
| 10 | B | `ai.classify` takes the allowed labels and returns one of them for each row; sentiment, summarize and generate_response return free text or a sentiment label. (Function names as of 2026; check the docs.) |
| 11 | B | Copilot interactions are recorded as activity events available through the audit log and the activity events API; capacity-unit consumption by workload is in the Fabric Capacity Metrics app. |
| 12 | — | Model answer: The agent treated FY2026 as calendar 2026 (Jan–Oct, $10,757,140.20) because it has no business rule for Meridian's fiscal year. Add an agent (or data source) instruction: "Fiscal year starts 1 October; FY2026 = 2025-10-01 to 2026-09-30; use Dates[FiscalYear]", retest, and record the pass. For report Copilot, put the same sentence in Prep data for AI → AI instructions, describe `Dates[FiscalYear]`, and create a verified answer for the FY revenue KPI so the question gets an author-approved figure. |
