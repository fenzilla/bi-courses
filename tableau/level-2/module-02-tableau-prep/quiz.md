# Module 02 knowledge check: Tableau Prep Builder

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain: Connect to and transform data).

1. In Tableau Prep Builder, which pane shows one card per field with a bar chart of that field's values?
   - A. Flow pane
   - B. Profile pane
   - C. Data grid
   - D. Changes pane

2. **[TDA]** An analyst connects a 169,502-row CSV to a flow. While building clean steps, the profile pane shows only 60,000 rows. What is the most likely explanation?
   - A. The file is corrupt after row 60,000
   - B. The input step's Data Sample setting is limiting rows during design; Run Flow will process all rows
   - C. A filter was added automatically by the Data Interpreter
   - D. Prep Builder cannot read more than 60,000 rows from a text file

3. True or false: a Tableau Prep flow saved as `.tflx` includes the local file inputs packaged with the flow, while `.tfl` saves only the flow definition.

4. Tomás's Category field contains `CAMPING`, `camping` and `Camping  ` (with trailing spaces). Which Group Values option is designed for exactly this kind of difference?
   - A. Pronunciation
   - B. Spelling
   - C. Common characters
   - D. Manual selection only

5. **[TDA]** A List Price field arrives as text with values such as `$34.99` and `79.99`. You change its data type to Number (decimal) in a clean step. What happens to `$34.99`?
   - A. It becomes 34.99
   - B. It becomes null
   - C. It becomes 0
   - D. Prep refuses the type change until the `$` is removed

6. Which DATEPARSE pattern correctly converts the East file's `09-Aug-2015`?
   - A. `"dd-mm-yyyy"`
   - B. `"MM-dd-yyyy"`
   - C. `"dd-MMM-yyyy"`
   - D. `"yyyy-MMM-dd"`

7. True or false: in an Aggregate step, any field you do not drag into Grouped Fields or Aggregated Fields is dropped from the step's output.

8. **[TDA]** You join Products (343 rows) to a 7-row category lookup with a **Left** join on Category. The Summary of Join Results shows the lookup bar with 6 included and 1 excluded, and one value in the lookup's Category list is red. What is true of the result?
   - A. The result has 294 rows
   - B. The result has 343 rows and the products in the unmatched category have a null manager
   - C. The join failed and must be changed to Inner
   - D. Prep automatically corrected the spelling so all 343 rows match

9. After unioning three customer files, the Mismatched Fields pane lists `State`, `ST` and `state`. What is the consequence if you leave it as is?
   - A. The union fails to run
   - B. The output has three State-like columns, each null for two of the three sources
   - C. Prep merges them automatically on Run Flow
   - D. Rows from Central and East are dropped

10. **[TDA]** Sam wants a published flow to run automatically every night on Tableau Cloud and to run a second dependent flow only if the first succeeds. Which of the following is required?
    - A. Tableau Public
    - B. A Viewer license for Sam
    - C. The Data Management add-on (Tableau Prep Conductor) for scheduled and linked tasks
    - D. A Script step calling Python

11. **Scenario.** Priya's three customer extracts arrive monthly with different headers, date formats and tier encodings. A colleague proposes unioning the three raw inputs first and fixing the fields afterwards in one clean step. Explain why the lab conforms each file *before* the union, and name the two diagnostics you would read after the union. (2–3 sentences)

12. **Scenario.** Lena asks for store revenue by month but the sales source is 169,502 order lines and the dashboard is slow. Describe how you would produce a store × month table in a Prep flow (steps and fields), how many rows Meridian's data yields, and why a student without Prep Builder could still produce the same table. (3–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The profile pane is the middle area with one card per field and value histograms; the flow pane shows steps, the data grid shows rows, the Changes pane lists edits. |
| 2 | B | Prep samples large inputs while you design (Data Sample tab: default, fixed number, or all data). Run Flow always processes every row. |
| 3 | True | `.tflx` is the packaged flow with local file inputs; `.tfl` is the flow definition only and expects the inputs at their original paths. |
| 4 | C | Common characters ignores case, spacing and punctuation. Spelling targets typos (edit distance); pronunciation targets names that sound alike. |
| 5 | B | Type conversion is silent: a value that cannot be parsed becomes null. Use `FLOAT(REPLACE([List Price], "$", ""))` first. |
| 6 | C | `dd` day, `MMM` abbreviated month name, `yyyy` year. Lowercase `mm` means minutes, so option A yields nulls. |
| 7 | True | The Aggregate step outputs only grouped and aggregated fields; this is also why grouping by every field removes exact duplicates. |
| 8 | B | A left join keeps every left row. The red value is a lookup category with no match; the 49 Water Sports products would carry a null CategoryManager. Inner would give 294 rows. |
| 9 | B | Union pairs fields by name. Three names mean three sparse columns. Merge them in the pane or rename upstream so the names agree. |
| 10 | C | Scheduling flows and linked tasks are Prep Conductor features, part of Data Management. Without it, published flows can only be run manually. |
| 11 | — | Model answer: Union matches fields by name and type, so unconformed inputs produce dozens of sparse columns and mixed types that are harder to fix after the fact; cleaning each branch (split names, DATEPARSE, CASE for tiers, boolean flags, renames) makes the union a simple stack. After the union, read the **Mismatched Fields** pane (should be empty) and the row count / field cards (24,000 rows, four LoyaltyTier values, zero null JoinDate). |
| 12 | — | Model answer: Input `sales_all.csv` keeping OrderID, OrderDate, StoreID, LineTotal; a clean step adds `DATETRUNC("month", [OrderDate])`; an Aggregate step groups by StoreID and Month with SUM(LineTotal) and COUNT DISTINCT(OrderID); an output writes a Hyper. Meridian yields 2,214 rows (36 stores × 58 months plus the four stores that opened later: S024 52, S037 29, S038 17, S039 28). Without Prep, the same table comes from a Custom SQL `GROUP BY StoreID, date(OrderDate,'start of month')` against `meridian.db` in Desktop, extracted to Hyper. |
