# Module 02 knowledge check: Connecting to data

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: Connecting to and preparing data).

1. Which of the following is **not** available in Tableau Public?
   - A. Connecting to a text (CSV) file
   - B. Creating a wildcard union
   - C. Connecting to a Microsoft SQL Server database
   - D. Relating two tables in the logical layer

2. True or false: On the Data Source page, double-clicking a table in the logical layer opens its physical layer, where joins and unions are defined.

3. **[TDS]** You connect to a folder of monthly CSV files that all share the same columns and want new monthly files to be included automatically after a refresh. Which approach should you use?
   - A. A manual (Specific) union, adding each file by name
   - B. A wildcard union with a pattern such as `sales_*.csv`
   - C. An inner join on OrderDate
   - D. A relationship on Table Name

4. After unioning text files, which two fields does Tableau add so you can tell which file each row came from?
   - A. Source and Sheet
   - B. Path and Table Name
   - C. File and Row Number
   - D. Connection and Folder

5. True or false: Switching a data source from Live to Extract creates the `.hyper` file immediately, before you leave the Data Source page.

6. **[TDS]** A Sales table is joined to a Returns table with a left join on OrderLineID. Some order lines have two return records. What happens to SUM(LineTotal)?
   - A. It is unchanged; joins never affect measures
   - B. It is overstated, because those order lines now appear twice
   - C. It is understated, because unmatched lines are dropped
   - D. Tableau displays an error about mismatched grain

7. Which statement about relationships in the logical layer is correct?
   - A. Tables are merged into one flat table when the data source is saved
   - B. You must choose inner, left, right or full outer for each relationship
   - C. Tableau decides the join per worksheet, using only the tables the sheet needs
   - D. Relationships are only available for database connections

8. **[TDS]** In a relationship's Performance Options, which setting tells Tableau that every key value in Sales has a matching row in Products?
   - A. Cardinality: Many to One
   - B. Referential Integrity: All records match
   - C. Referential Integrity: Some records match
   - D. Cardinality: One to One

9. True or false: A data source filter applies to every worksheet that uses the data source and cannot be switched off from an individual sheet.

10. Which file type contains the data source definition (connection, relationships, renamed and hidden fields) **and** the extract, but no worksheets?
    - A. `.twb`
    - B. `.twbx`
    - C. `.tds`
    - D. `.tdsx`

11. **Scenario.** Tomás sends you a second Products file in which ProductID is stored as text (`"1001"`), while Sales stores it as a whole number. You need to join them in the physical layer. What do you do, and what is a cleaner long-term fix? (2–3 sentences)

12. **Scenario.** Lena wants revenue by Region and, in a few weeks, revenue versus target by store and month from a Targets table that has one row per store, category and month. Should you join Targets to Sales in the physical layer or relate it in the logical layer? Why? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | Tableau Public has the file connectors and the full Data Source page (unions, relationships) but no database connectors. |
| 2 | True | The logical layer shows separate tables and noodles; double-clicking a table opens the physical layer for joins and unions. |
| 3 | B | A wildcard union matches files by pattern and picks up new matching files on refresh; a manual union is fixed to the files you chose. |
| 4 | B | Path holds the full file path and Table Name the file (or sheet) name; some versions also show File Paths. Hide them once verified. |
| 5 | False | Tableau creates the extract when you leave the Data Source page (or save), prompting you for where to store the `.hyper`. |
| 6 | B | A join produces one row per matching pair, so a line with two returns appears twice and its LineTotal is counted twice; no error is raised. |
| 7 | C | Relationships keep tables separate; Tableau writes a per-sheet query at the sheet's level of detail and skips unused tables. |
| 8 | B | Referential integrity describes whether keys match; *All records match* lets Tableau simplify queries. Cardinality describes how many rows share a key. |
| 9 | True | Data source filters are global to the data source and run early in the order of operations; sheet filters cannot override them. |
| 10 | D | `.tds` is the definition alone; `.tdsx` packages it with the extract; `.twb`/`.twbx` are workbooks and include worksheets. |
| 11 | — | Model answer: In the join clause, open the field dropdown on the Sales side and choose **Create Join Calculation**, entering `STR([ProductID])` so both sides are text (or convert the text side with `INT`). The cleaner fix is to change the data type at the source using the data type icon on the Data Source page, or to fix the export, so no join calculation is needed. |
| 12 | — | Model answer: Relate it. Targets is at store × category × month grain while Sales is at order-line grain; a join would repeat each target across every matching sales line and overstate targets (and could duplicate sales if several target rows matched). A relationship keeps each table at its own grain, so SUM(TargetRevenue) and SUM(LineTotal) are each aggregated correctly before being combined. |
