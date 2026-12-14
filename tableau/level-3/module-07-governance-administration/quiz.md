# Module 07 knowledge check: Governance and administration

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain *Publish and manage content*). Questions marked **[Tableau Server/Cloud admin]** are in the style of the Tableau Server Certified Associate / Cloud administrator learning path.

1. **[TDA]** A workbook in a project whose permissions are **Locked (including nested)** was published by an analyst who belongs only to the **Meridian Analysts** group, which has the View template on that project. The analyst, as owner, wants to grant a colleague Web Edit on the workbook. What happens?
   - A. The owner can grant it because owners always control permissions on their own content
   - B. The owner cannot change the workbook's permissions; only a project leader or administrator can change the project's rules
   - C. The owner can grant it only if the colleague is a Creator
   - D. The permission is granted but ignored until the project is unlocked

2. True or false: On Tableau Cloud, the highest administrative role available to a customer is **Site Administrator Creator**; there is no Server Administrator role because Tableau operates the server.

3. Which Tableau Blueprint governance area does the rule "every published data source must have a description, field comments and visible lineage" belong to?
   - A. Content governance: content validation
   - B. Data governance: metadata management
   - C. Content governance: authorization
   - D. Data governance: data security

4. **Scenario.** Sam asks why Chen Wei, who left Meridian six weeks ago, still appears on the Users page as a licensed Creator who owns four items, two of them in Prod. Which two mechanisms would have prevented this, and what should happen to the four items now? (2–3 sentences)

5. **[TDA]** You want a Creator's Tableau Desktop to stop working automatically when their site account is deactivated. Which licensing mechanism makes this possible?
   - A. Core-based licensing
   - B. Login-based licence management
   - C. A product key tied to the site
   - D. The Explorer (can publish) site role

6. **[Tableau Server/Cloud admin]** Which Advanced Management feature is available on Tableau Server but **not** on Tableau Cloud?
   - A. Content Migration Tool
   - B. Activity log
   - C. Resource Monitoring Tool
   - D. Extended Admin Insights retention

7. In the Admin Insights project, which data source would you use to find the number of distinct users who opened a view in the last 30 days?
   - A. Site Content
   - B. Groups
   - C. TS Events
   - D. Viz Load Times

8. True or false: Tableau Cloud customers choose when their site is upgraded to a new quarterly release, in the same way a Server administrator schedules `tsm` upgrades.

9. **[TDA]** A data source has failed its last three scheduled extract refreshes. Six workbooks in a certified project depend on it. What is the most appropriate immediate action?
   - A. Delete the data source so that the workbooks stop showing stale data
   - B. Set a data quality warning on the data source, notify the owner and fix or unschedule the refresh
   - C. Move the data source to the Archive project
   - D. Remove the certification and republish the workbooks with embedded extracts

10. **[Tableau Server/Cloud admin]** Meridian wants group membership in Tableau Cloud to follow the groups in Microsoft Entra ID without anyone editing Tableau by hand. Which configuration is required?
    - A. SAML single sign-on only
    - B. SCIM provisioning from the identity provider
    - C. Tableau Bridge
    - D. A locked project per group

11. **[Tableau Server/Cloud admin]** On the sample site, 7 of 40 items have had no views in 180 days and 3 of 13 scheduled refreshes failed. Which two BI Health KPIs do these facts feed, and what are their values?
    - A. Stale content % = 17.5% and extract success rate = 76.9%
    - B. View rate = 82.5% and slow views = 23.1%
    - C. Active users = 33 and stale content % = 7.0%
    - D. Stale content % = 7.0% and extract success rate = 23.1%

12. **Scenario.** Priya wants to promote the `Sales – Executive Overview` workbook from Sandbox/Sales to Certified/Sales every Friday. The site has no Advanced Management licence. Describe the promotion procedure she should document and name the one capability of the Content Migration Tool she will have to replace by hand. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | In a locked project, content permissions are the project's; owners cannot edit them. Changing access means changing the project rule, which project leaders and administrators do. |
| 2 | True | Cloud has Site Administrator Creator / Explorer at the top; Server adds Server Administrator because the customer runs TSM, processes and sites. |
| 3 | B | Descriptions, field comments and lineage are metadata about a data source: Blueprint's data governance, metadata management area. |
| 4 | — | Model answer: SCIM provisioning from the identity provider would have deactivated the account when HR offboarded him, and login-based licence management would have ended his Desktop activation; a quarterly licence review would have caught the seat even without SCIM. Now the owner-change procedure applies: reassign the four items to the domain steward with Change Owner, re-test any subscription or embedded credential that ran as Chen, apply the stale rule to the two Default-project items, and release the Creator seat. |
| 5 | B | With login-based licence management, Desktop and Prep activate by signing in to the site; a deactivated account cannot sign in, so the activation lapses. |
| 6 | C | The Resource Monitoring Tool reads hardware and process metrics, which only exist for a server the customer runs. CMT, the activity log and extended retention apply to Cloud. |
| 7 | C | TS Events holds one row per event with user, type and time; counting distinct users on view events in the window gives active users. Site Content is per item, Groups is membership, Viz Load Times is performance. |
| 8 | False | Cloud pods are upgraded on Tableau's schedule; the administrator reads release notes and the pod's maintenance window on the Trust site but cannot defer. |
| 9 | B | A failing certified source is a data-governance incident: warn consumers with a data quality warning, hold the owner accountable, and fix or unschedule within the week. Deleting or archiving breaks the six workbooks; removing certification hides the problem. |
| 10 | B | SCIM pushes user creation, group membership and deactivation from the IdP into Tableau Cloud. SAML only handles sign-in. |
| 11 | A | Stale content % = 7 ÷ 40 = 17.5%; extract success rate = 10 ÷ 13 = 76.9%. The other options invert the ratios. |
| 12 | — | Model answer: download the workbook with Tableau Desktop or `server.workbooks.download()`, repoint it from the Sandbox data source to Meridian Sales (Certified) with Data → Replace Data Source (or edit the `.twb` XML), publish to Certified/Sales with Overwrite, reassign the owner to the steward, verify the total ($50,613,219.96) and the RLS test, and rely on the locked project for permissions. The capability she replaces by hand is CMT's data-source and project **mapping** (with its transformations); the manual path has no mappings, so the repoint is a Desktop step. |
