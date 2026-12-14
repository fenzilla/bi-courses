# Module 05 knowledge check: Tabular Editor, DAX Studio and the external-tools ecosystem

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** or **[DP-600]** are written in the style of that certification exam (PL-300 *Model the data: optimize model performance* and *Secure and maintain Power BI*; DP-600 *Implement and manage semantic models*).

1. You install a tool and its `.pbitool.json` file lands in the External Tools folder, but the **External Tools** tab does not appear in Power BI Desktop. What is the most likely reason?
   - A. The tool needs a Premium licence
   - B. Desktop was already open; it reads the folder only at start-up
   - C. External tools only work with `.pbip` projects, not `.pbix` files
   - D. The file must be placed in the user's Documents folder

2. True or false: Tabular Editor 2 is a free, open-source tool that can run C# scripts, run the Best Practice Analyzer and save a model as TMDL; Tabular Editor 3 is a paid product that adds a richer DAX editor, debugger and macros.

3. In a Tabular Editor C# script, what does `m.DaxObjectName` return for a measure named `Gross Margin`?
   - A. `Gross Margin`
   - B. `'_Measures'[Gross Margin]`
   - C. `[Gross Margin]`
   - D. `_Measures.Gross Margin`

4. **[PL-300]** A model has a `Dates` table marked as a date table. You generate `Total Revenue YoY %` as `DIVIDE ( [Total Revenue] - [Total Revenue PY], [Total Revenue PY] )` where `Total Revenue PY = CALCULATE ( [Total Revenue], DATEADD ( 'Dates'[Date], -1, YEAR ) )`. For the year 2025 the measure returns 12.90 %. Which value does it return for 2022, the first year in the data?
   - A. 0.00 %
   - B. 100.00 %
   - C. Blank
   - D. An error

5. In Tabular Editor's Best Practice Analyzer, what does a rule's `FixExpression` enable?
   - A. Automatic deletion of every object that violates the rule
   - B. A one-click **Apply fix** (or a generated script) that sets the property for every finding at once
   - C. Changing the rule's severity from Error to Warning
   - D. Sending the finding to Microsoft

6. **Scenario.** The BPA reports *Relationship columns should be of integer data type* (Warning) for `Sales[OrderDate] → Dates[Date]` and *Do not summarize numeric columns* (Error) for `Dates[Year]`. Sam wants the model deployable this week. What do you do with each finding, and why? (2–3 sentences)

7. **[PL-300]** Regional managers must not be able to see `Customers[Email]` at all, including through Analyze in Excel. Which approach meets the requirement?
   - A. Hide the column in Report view
   - B. Create a row-level security filter on `Customers`
   - C. Set object-level security on `Customers[Email]` to **None** for the Region Manager role in Tabular Editor
   - D. Remove the column from every report page

8. True or false: ALM Toolkit can compare two semantic models and deploy only the measures you select, while leaving the target's partitions and role members untouched if the corresponding options are ticked.

9. **Scenario.** Lena needs a corrected DAX expression for `Attainment %` in the Prod model this afternoon. The Prod model uses incremental refresh on `Sales` and a full refresh takes two hours. The team's deployment pipeline would redeploy the whole model from Dev, which also contains three unfinished measures. Which tool and steps do you recommend? (2–3 sentences)

10. **[DP-600]** In DAX Studio, Server Timings for a query shows Total 3,100 ms, FE 2,800 ms, SE 300 ms, SE Queries 4, and the physical query plan has a line with 169,502 Records. Which conclusion is best supported?
    - A. The storage engine is the bottleneck; add an aggregation table
    - B. The storage engine returned the fact table's rows and the formula engine did the filtering; rewrite the measure to filter in the storage engine
    - C. The cache was warm, so the numbers are unreliable
    - D. The model needs more relationships

11. Which DAX Studio feature lets you test a rewritten measure against the model without changing the model?
    - A. **Define Measure**, which places the measure's DAX in a `DEFINE` block of the query
    - B. **Export Metrics**
    - C. **Clear Cache then Run**
    - D. **Static Excel** output

12. What does `labs.run_model_bpa(dataset=..., workspace=..., return_dataframe=True)` from `semantic-link-labs` return?
    - A. A refreshed copy of the semantic model
    - B. A pandas DataFrame of Best Practice Analyzer findings for the published model
    - C. The model's VertiPaq metrics as a `.vpax` file
    - D. A list of reports that use each measure

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Desktop scans the External Tools folder once when it starts; restart Desktop after installing a tool. No licence is involved and the folder is fixed under Program Files (x86)\Common Files. |
| 2 | True | TE2 is free and open source with scripting, BPA and TMDL save-to-folder; TE3 is commercial and adds the editor comfort, debugger, pivot grid, built-in VertiPaq Analyzer and macros. |
| 3 | C | `DaxObjectName` returns the reference as DAX expects it in a measure expression: the name in square brackets. |
| 4 | C | `DATEADD` to 2021 finds no dates in the data, so PY is blank; `DIVIDE` by blank returns blank rather than an error. The lab's matrix shows an empty 2022 cell. |
| 5 | B | A `FixExpression` is a property assignment such as `SummarizeBy = AggregateFunction.None`; BPA offers **Apply fix** for all findings or **Generate fix script** so you can review first. |
| 6 | — | Model answer: fix `Dates[Year]` now (Apply fix sets Summarize By to None; it is metadata, changes no numbers and removes an Error that blocks deploy). Mark the relationship warning as Ignore with a comment, because fixing it means re-keying Sales on `DateKey`, a model-shape change that needs its own release and testing; the Meridian policy is zero errors and documented warnings. |
| 7 | C | Only object-level security removes the column from the model for role members, which also covers Analyze in Excel and Build users. Hiding is cosmetic; RLS filters rows, not columns; removing from pages leaves the field available. |
| 8 | True | ALM Toolkit's compare lists each object's status; actions are set per object (Create/Update/Delete/Skip) and the Options dialog has retain-partitions and retain-roles-and-members settings. |
| 9 | — | Model answer: use ALM Toolkit with Desktop (or the fixed Dev model) as source and Prod as target over the XMLA endpoint (Read Write required); Compare, set `Attainment %` to Update and everything else to Skip, tick Retain partitions and Retain roles and role members, Validate Selection, Update. It is a metadata-only change, so no refresh and the three unfinished Dev measures stay out of Prod; log the change ticket and commit the TMDL to Git the same day. |
| 10 | B | FE dominates with few SE queries and a 169,502-record line: the storage engine handed back the whole fact table and the formula engine iterated it, the FILTER-over-Sales pattern. A boolean filter on the dimension column moves the work into the SE. |
| 11 | A | `DEFINE MEASURE` creates a query-scoped measure that overrides the model's measure of the same name for that query only; the model is untouched. |
| 12 | B | `run_model_bpa` applies Best Practice Analyzer rules to a published semantic model from a Fabric notebook and, with `return_dataframe=True`, returns the findings as a DataFrame you can filter, store or email. |
