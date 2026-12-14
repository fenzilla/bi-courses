# Module 11 knowledge check: Publishing and sharing

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam's "Deploy and maintain assets" domain.

1. You click **Home → Publish** in Power BI Desktop and choose a workspace. What appears in the workspace?
   - A. One item: the report, which contains the data
   - B. Two items: a semantic model and a report, both named after the file
   - C. Two items: a dashboard and a report
   - D. Three items: a semantic model, a report and a dashboard

2. True or false: a Power BI dashboard can contain tiles pinned from several different reports, but it cannot have slicers.

3. **[PL-300]** Marcus must open the Meridian report, use slicers and export data, but must not be able to edit visuals or add other people to the workspace. Which workspace role should you assign?
   - A. Admin
   - B. Member
   - C. Contributor
   - D. Viewer

4. Which statement about My workspace is correct?
   - A. You can publish an app from My workspace
   - B. Other people can be given the Viewer role on My workspace
   - C. A Free licence is enough to publish to My workspace
   - D. My workspace content stays available to the organisation after you leave

5. **[PL-300]** A semantic model imports CSV files from `C:\Meridian\data` on an analyst's laptop. After publishing, scheduled refresh fails. Which two actions would each make scheduled refresh succeed? (Choose two.)
   - A. Install the on-premises data gateway (personal mode) on the laptop and map the data source to it
   - B. Move the files to a SharePoint Online document library and re-point the queries to the SharePoint folder connector
   - C. Increase the refresh frequency to 48 times per day
   - D. Assign the analyst the Admin role on the workspace

6. What is the maximum number of scheduled refreshes per day for a semantic model in a workspace on shared (Pro) capacity?
   - A. 1
   - B. 8
   - C. 24
   - D. 48

7. True or false: after you publish an app, editing a report in the workspace immediately changes what app users see.

8. Which sharing option sends data to the public internet with no sign-in and should never be used for Meridian revenue?
   - A. Share link set to "People in your organization"
   - B. Embed in SharePoint Online
   - C. Publish to web
   - D. Direct access

9. **[PL-300]** Dana, Marcus and Lena all have Free licences. The Meridian Analytics workspace is on shared capacity (no Fabric or Premium capacity). You share the report with them. What happens when they open the link?
   - A. They can open it; sharing only requires the author to have Pro
   - B. They cannot open it; consumers need a Pro licence unless the workspace is on an F64+ or Premium capacity
   - C. They can open it in read-only mode but cannot use slicers
   - D. They can open it only from the Power BI Mobile app

10. Which Power BI feature creates an Excel workbook with a pivot table that is live-connected to the semantic model, with no copy of the data?
    - A. Export to PDF
    - B. Analyze in Excel
    - C. Subscribe to report
    - D. Export data from a visual

11. **Scenario.** Sam says: "Install the personal-mode gateway on your laptop and we're done." You will be on leave for two weeks next month, and Lena's finance team also wants to refresh their own model from a shared network folder. What is wrong with Sam's plan, and what do you propose instead? (2–3 sentences)

12. **Scenario.** Priya wants to build her own e-commerce report using the measures and relationships from the Meridian Sales semantic model, without duplicating data or waiting for you. Describe how she does it and what permission she needs. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Publishing creates a semantic model (queries, tables, relationships, measures, data) and a report (pages and visuals) that is bound to it; both take the file name until renamed. |
| 2 | True | Dashboards are a single canvas of tiles from one or many reports; filtering happens in the underlying report, and dashboards have no slicers. |
| 3 | D | Viewer is read-only with full interactivity (and export if allowed). Contributor can edit content; Member and Admin can manage access. |
| 4 | C | Free users can publish to My workspace only. It cannot publish apps, cannot have other members, and is tied to the user's account. |
| 5 | A, B | A local path is reachable only through a gateway, or the data must move to a cloud location (OneDrive/SharePoint) the Service can read with OAuth2. Frequency and roles do not create connectivity. |
| 6 | B | Shared (Pro) capacity allows up to 8 scheduled refreshes per day; Premium, PPU and Fabric capacity allow up to 48. |
| 7 | False | An app is a published snapshot of the selected items. Changes in the workspace reach app users only after you click Update app. |
| 8 | C | Publish to web creates an anonymous public embed code with no security; it is for public data only and is usually restricted by tenant admins. |
| 9 | B | On shared capacity both the sharer and every consumer need Pro (or PPU for PPU content). Free users can view shared content only in workspaces on F64+ or Premium capacity. |
| 10 | B | Analyze in Excel downloads a workbook connected live to the semantic model; measures and columns appear as pivot fields. Requires Build permission. |
| 11 | — | Model answer: personal mode runs only while your laptop is on and signed in, serves only your own semantic models, and cannot share connections, so refresh dies during your leave and Lena cannot use it. Propose a standard-mode gateway on an always-on server with the network folder registered as a shared data source, or move both teams' files to SharePoint/OneDrive so no gateway is needed. |
| 12 | — | Model answer: in Desktop she uses Get data → Power BI semantic models, selects Meridian Sales, and builds a thin report with a live connection (no data copied), then publishes it to a workspace. She needs Build permission on the semantic model, granted via the share dialog's "allow recipients to build" option, directly on the model's permissions, or by being a Contributor or above in its workspace. |
