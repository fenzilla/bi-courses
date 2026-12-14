# Fabric data agent: test questions for the Meridian model (Lab 9, Part F)

Ask each question exactly as written, record the agent's answer, and mark PASS when it matches the expected value (rounding to the displayed precision is fine). Expected values come from `shared-data/REFERENCE_NUMBERS.md` unless a method is stated.

| # | Question | Expected answer | Where it comes from |
|---|---|---|---|
| 1 | What was total revenue in 2025? | $11,815,659.61 | Revenue by year |
| 2 | Which category had the highest revenue in 2025 and how much? | Water Sports, $4,634,831.55 (39.23% of 2025) | 2025 revenue by category; share computed as 4,634,831.55 ÷ 11,815,659.61 |
| 3 | What is our overall return rate? | 7.63% (12,937 returns ÷ 169,502 order lines) | Returns by category, total row |
| 4 | Which category has the highest return rate, and what is the most common return reason? | Footwear 15.49%; Wrong size (4,499 returns, 34.8%) | Returns by category; reason counts from returns.csv |
| 5 | What share of revenue was online in 2025? | 45.65% | Revenue by channel and year |

## Follow-up questions that usually expose gaps (document what happens)

| Question | Common failure | Instruction that fixes it |
|---|---|---|
| What was revenue in FY2026? | Treats FY as calendar 2026 ($10,757,140.20) instead of Oct 2025–Sep 2026 ($12,961,664.15) | "Fiscal year starts 1 October. FY2026 = 2025-10-01 to 2026-09-30. Use Dates[FiscalYear]." |
| How many new customers did we get in 2025? | Returns distinct customers who ordered in 2025 (15,233) instead of first-order-year 2025 (1,892) | "New customers in a year = customers whose first order was in that year. Use Customers[First Order Year]." |
| Return rate by month for 2025 | Divides returns by orders, or by lines in the same ReturnDate month without saying so | "Return Rate % = Return Count ÷ Line Count. Returns are dated by ReturnDate, lines by OrderDate." |
| Revenue growth last year | Ambiguous "last year"; sometimes 2026 vs 2025 (−8.96%, partial year) | "Growth questions compare full calendar years unless a month is named. 2026 is Jan–Oct only." |
| Show me margin by store manager | Employees is excluded from selected tables | Add Employees, or answer that the agent is scoped to sales and returns |

## Record sheet

| # | Question | Agent answer | PASS/FAIL | Note / instruction added |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| F1 | | | | |
| F2 | | | | |
| F3 | | | | |
