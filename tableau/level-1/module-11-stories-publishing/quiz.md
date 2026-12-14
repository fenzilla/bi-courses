# Module 11 knowledge check: Stories, publishing and sharing

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam (domain: *Sharing insights*, 25% of the exam).

1. **[TDS]** You adjust a filter on a story point and want the change to be what viewers see. Which button do you click?
   - A. Revert
   - B. Duplicate
   - C. Update
   - D. Blank

2. True or false: A story point can contain a dashboard, not just a single worksheet.

3. Which navigator style shows each caption as a clickable box across the top of the story?
   - A. Dots
   - B. Numbers
   - C. Arrows only
   - D. Caption boxes

4. **[TDS]** Which statement about Tableau Public is correct?
   - A. Workbooks may use live connections to any database
   - B. Data must be an extract and a workbook is limited to 15 million rows
   - C. Hiding a viz from your profile makes it inaccessible to anyone without your password
   - D. Tableau Public refreshes CSV-based extracts nightly

5. True or false: On Tableau Public, turning off "Allow workbook and data download" prevents other people from downloading your workbook and its data, but anyone with the link can still view the viz.

6. **[TDS]** Which file type contains the workbook definition **and** the data?
   - A. .twb
   - B. .tds
   - C. .twbx
   - D. .hyper is the only file that can ever contain data

7. Put these Tableau Cloud objects in order from the largest container to the smallest.
   - A. View → Workbook → Project → Site
   - B. Site → Project → Workbook → View
   - C. Project → Site → Workbook → View
   - D. Site → Workbook → Project → View

8. **[TDS]** Which of the following is a reason to publish a data source separately from the workbook?
   - A. It allows the workbook to be saved as a .twb
   - B. Several workbooks can share one certified source with one refresh schedule
   - C. It removes the need for an extract on Tableau Public
   - D. It lets Viewers edit calculated fields

9. True or false: Tableau Server, because it is installed inside your own network, does not need Tableau Bridge to refresh an extract from an on-premises database.

10. A user has the **Viewer** site role. The project grants their group the **Publish** permission template. Can they publish a workbook to that project?
    - A. Yes, content permissions override the site role
    - B. Yes, but only through web authoring
    - C. No, the effective permission is the lesser of site role and content permission
    - D. No, Viewers cannot open projects

11. **Scenario.** Lena Okafor wants an email every Monday at 8 am with the Sales Overview dashboard, and she also wants to be told the moment yearly revenue passes $11M. Which Tableau Cloud features do you set up, on what kind of view, and what prerequisite does the second one have? (2–3 sentences)

12. **Scenario.** Sam Kowalczyk publishes the Meridian Sales extract (built from `sales_all.csv` on his laptop) to Tableau Cloud and tries to schedule a nightly refresh. Cloud will not let him. Explain why and what he must put in place. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | Update saves the current state to the point; Revert discards changes; Duplicate copies the point; Blank adds an empty one. |
| 2 | True | Story points hold a worksheet or a dashboard; Lab 11 point 1 is the Sales Overview dashboard. |
| 3 | D | Caption boxes is the default navigator style; Numbers, Dots and Arrows only are the alternatives on the Layout tab. |
| 4 | B | Public requires extracts, has no database connectors and caps a workbook at 15 million rows; hidden vizzes still open from their link; only Google Sheets data refreshes automatically. |
| 5 | True | The download toggle protects the workbook and data; visibility is controlled by the link and the Show Viz on Profile setting, and hidden is not private. |
| 6 | C | A .twbx packages the .twb with extracts and local files. A .twb and a .tds are XML only; .hyper is an extract file but .twbx and .tdsx contain data too. |
| 7 | B | Site contains projects (which can nest), projects contain workbooks and data sources, workbooks contain views. |
| 8 | B | A published data source is a single source of truth: reuse, one refresh schedule, certification. It does not change file types, Public limits or Viewer capabilities. |
| 9 | True | Server sits inside the network and reaches internal sources directly; Bridge exists for Tableau Cloud. |
| 10 | C | Effective permission is the lesser of site role and content permission; a Viewer's site role never allows publishing. |
| 11 | — | Model answer: a **subscription** on the Sales Overview view (Watch → Subscriptions, weekly, Monday 8 am, image or PDF) and a **data-driven alert** (Watch → Alerts) on a view with a continuous numeric axis such as Revenue by Year, condition above $11,000,000. The alert cannot be set on a text-only KPI tile because there is no axis to select. |
| 12 | — | Model answer: Tableau Cloud is hosted outside Meridian's network and cannot open a file on Sam's laptop, so it cannot run the refresh itself. He must install **Tableau Bridge** on a Windows machine inside the network that stays on, sign it in to the site, and set the data source to refresh with Bridge; Bridge then reads the file and pushes the fresh extract to Cloud. |
