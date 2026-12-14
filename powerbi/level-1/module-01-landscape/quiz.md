# Module 01 knowledge check: The BI landscape and the Power BI ecosystem

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the Microsoft PL-300 Power BI Data Analyst exam.

1. Which sequence correctly lists the six steps of the analytics workflow taught in this course?
   - A. Visualize → Get → Model → Transform → Share → Calculate
   - B. Get → Transform → Model → Calculate → Visualize → Share
   - C. Get → Model → Transform → Visualize → Calculate → Share
   - D. Share → Get → Transform → Calculate → Model → Visualize

2. True or false: Power BI Desktop is free and you can build a complete report in it without signing in to any account.

3. Which component of the Power BI ecosystem is where you publish a report so that colleagues can see it, schedule its refresh and control who has access?
   - A. Power BI Desktop
   - B. Power BI Report Builder
   - C. The Power BI Service (app.powerbi.com)
   - D. The `.pbix` file

4. **[PL-300]** A report author has a Power BI Pro licence and publishes a report to a shared workspace that is *not* on a Fabric capacity. A colleague with only a Free licence tries to open the report. What is the result?
   - A. The colleague can view it, because viewing is always free
   - B. The colleague can view it on mobile only
   - C. The colleague cannot view it; they need a Pro (or PPU) licence, or the workspace must be on an F64-or-larger capacity
   - D. The colleague can view it after the author exports it to Excel

5. Which licence option moves the cost from individual users to compute bought by the organization, and from the F64 size upward lets Free users view content?
   - A. Free
   - B. Pro
   - C. Premium Per User (PPU)
   - D. Fabric capacity (F SKUs)

6. True or false: Microsoft Fabric replaced the Power BI Service with a completely separate website, so reports published from Desktop no longer appear at app.powerbi.com.

7. In Power BI Desktop, which view shows the actual loaded rows of one table in a grid, so you can confirm that `sales_all` has 169,502 rows?
   - A. Report view
   - B. Table view
   - C. Model view
   - D. DAX query view

8. **[PL-300]** You drag the numeric column `LineTotal` onto an empty canvas. Power BI creates a visual whose field well reads **Sum of LineTotal**, with no formula written. What is this behaviour called, and where is the default controlled?
   - A. A calculated column; controlled in Power Query
   - B. An implicit measure produced by the column's default summarization; controlled on the Column tools tab
   - C. A quick measure; controlled on the Modeling tab
   - D. A DAX query; controlled in DAX query view

9. Which of the following is **not** one of the three panes shown by default on the right of Report view?
   - A. Filters
   - B. Visualizations
   - C. Data
   - D. Applied Steps

10. **Scenario.** Priya (E-commerce) says: "I need to see the sales numbers from my MacBook. Can I just use Power BI in the browser for the Level 1 labs?" What do you tell her, and what options does she have? (2–3 sentences)

11. **Scenario.** Dana's revenue card shows **50.61M**, but she wants to see the exact figure to the cent. A colleague suggests opening Power Query to fix the number. What is the actual cause, and what is the one-minute fix? (2–3 sentences)

12. **[PL-300]** On the Home ribbon, which button do you use to start connecting to a local CSV file, and which neighbouring button is for browsing semantic models, lakehouses and warehouses in Microsoft Fabric instead?
   - A. Get data; OneLake catalog
   - B. Transform data; Publish
   - C. New visual; Enter data
   - D. Refresh; Recent sources

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Get → Transform → Model → Calculate → Visualize → Share is the workflow and also the order of Modules 2–11. |
| 2 | True | Desktop is a free Windows application; sign-in is only required to publish to the Service. |
| 3 | C | The Service is the cloud layer for sharing, refresh and permissions; Desktop builds, Report Builder makes paginated reports, and a `.pbix` is just the file. |
| 4 | C | Without a capacity, both author and viewer need Pro (or PPU). Mobile does not bypass licensing, and an Excel export is not viewing the report. |
| 5 | D | Fabric capacity (F SKUs) is paid by the organization for compute; from F64 upward Free users can consume content. Authors still need Pro to publish. |
| 6 | False | The Fabric portal and the Power BI Service are the same site; app.powerbi.com still works and Power BI is one Fabric workload. |
| 7 | B | Table view (formerly Data view) shows rows; Report view is the canvas, Model view shows relationships, DAX query view runs queries. |
| 8 | B | Numeric columns have a default summarization (Sum for LineTotal) that creates an implicit measure on the fly; you change it under Column tools → Summarization. |
| 9 | D | Applied Steps is a pane in the Power Query editor (Module 3), not in Report view. |
| 10 | — | Model answer: Power BI Desktop is Windows-only and the browser Service cannot open local files or build the model the labs require, so a Mac alone is not enough. She needs Windows: a VM with Parallels Desktop, VMware Fusion or UTM, or a cloud Windows desktop such as Windows 365 or Azure Virtual Desktop, and then installs Desktop from the Microsoft Store inside it. |
| 11 | — | Model answer: Nothing is wrong with the data; the card's **Display units** setting defaults to Auto and abbreviates to millions. Select the card, open Format visual → Callout value, set Display units to None and decimal places to 2, and it reads $50,613,219.96. Power Query is for cleaning data before load, not for display formatting. |
| 12 | A | Get data opens the connector gallery (Text/CSV for a local file); the OneLake catalog button beside it browses Fabric items and is not needed in Level 1. |
