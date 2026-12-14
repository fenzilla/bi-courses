# Module 11 knowledge check: Tableau Cloud/Server for analysts

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain *Publish and manage content*: publishing, permissions, scheduling, data source management, row-level security).

1. **[TDA]** A user with the **Viewer** site role belongs to a group that has the **Explore** permission template on a project. Which capability does the user actually have on workbooks in that project?
   - A. Web Edit
   - B. Download Full Data
   - C. Download Summary Data
   - D. Download Workbook / Save As

2. True or false: In a project whose permissions are **Locked**, the owner of a workbook can still change the permissions on that workbook.

3. Which statement about how Tableau combines permission rules is correct?
   - A. A user's own rule always overrides any group rule
   - B. An explicit Denied from any rule overrides an Allowed from another rule, unless the user is the owner, a project leader or an administrator
   - C. Allowed overrides Denied whenever the user is in more than one group
   - D. Unspecified capabilities are treated as Allowed for Explorers

4. **[TDA]** You publish a data source that connects to a PostgreSQL database and set authentication to **Prompt user**. What is the consequence?
   - A. Scheduled extract refreshes cannot run because no credentials are stored
   - B. Only site administrators can view workbooks that use the data source
   - C. Row-level security filters are ignored
   - D. The data source is published as a live connection only

5. Meridian's Tableau Cloud site needs to refresh an extract nightly from a SQL Server inside the office network. Which component makes this possible?
   - A. Tableau Prep Conductor
   - B. Tableau Bridge
   - C. Tableau Catalog
   - D. A custom extract refresh schedule alone

6. True or false: `USERNAME()` on Tableau Cloud returns the user's display name, such as "Catherine King".

7. **[TDA]** You created a row-level security calculation and placed it on the **Filters** shelf of every sheet in a workbook, then published the workbook. Which risk remains?
   - A. The filter is evaluated at extract-creation time, so it is the same for every user
   - B. Someone with Web Edit or Download Workbook can remove the filter or read the full extract
   - C. Subscriptions ignore Filters-shelf filters
   - D. The calculation cannot reference `USERNAME()` outside a data source filter

8. On Tableau Cloud, how does an analyst test what a specific site user will see in a row-level-secured view?
   - A. Impersonate the user from the Users page in the browser
   - B. Sign out and sign in as that user with their password
   - C. In Tableau Desktop, connected to the site, use **Filter as User** in the status bar
   - D. Add the user to the Administrators group temporarily

9. Which two features require the **Data Management** add-on? (Choose the best single answer.)
   - A. Certifying a data source and locking a project
   - B. Lineage (Catalog) and data quality warnings
   - C. Subscriptions and data-driven alerts
   - D. Custom views and comments

10. **[TDA]** Dana (Viewer) wants the Sales Overview emailed every Monday with Region set to Online, without asking the analytics team to build anything. Which approach works?
    - A. Viewers cannot subscribe, so an Explorer must subscribe on her behalf
    - B. She saves a **custom view** with Region = Online and creates a weekly **subscription** to that custom view
    - C. She creates a data-driven alert on the Region filter
    - D. She downloads the workbook and opens it in Tableau Reader each Monday

11. **Scenario.** Sam publishes `Meridian Sales (RLS)` and the five regional managers each see their region correctly, but Marcus, whose entitlement row says `All`, sees an empty dashboard. The entitlement table was joined to Stores on `Region = Region`. What went wrong and what is the fix? (2–3 sentences)

12. **Scenario.** Tomás asks you to rename `Line Total` to `Net Revenue` in the certified published data source that nine workbooks use. Describe the steps you take before, during and after the change so that nothing breaks for viewers. (3–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | The site role is a ceiling. Explore grants Web Edit, Download Full Data and Download Workbook, but the Viewer role does not include them, so the user keeps only View-level capabilities such as Download Summary Data. |
| 2 | False | Locked means the project's rules apply to every item and content owners cannot change them; only project leaders and administrators can, by editing the project. |
| 3 | B | Denied beats Allowed; unspecified is effectively denied; owners, project leaders and administrators bypass the rules. There is no "user rule always wins" shortcut. |
| 4 | A | Prompt user means each viewer supplies credentials at view time; an unattended scheduled refresh has nobody to prompt, so it cannot run. Embedded credentials are required for schedules. |
| 5 | B | Tableau Bridge runs inside the network and executes refreshes for Tableau Cloud. Prep Conductor schedules flows, Catalog is lineage, and a schedule alone cannot reach an on-premises server. |
| 6 | False | `USERNAME()` returns the site username, which on Tableau Cloud is the email address. `USERFULLNAME()` returns the display name and should never be used for security. |
| 7 | B | A Filters-shelf filter is part of the workbook; anyone who can web edit or download the workbook or full data can remove or bypass it. A data source filter cannot be removed by a workbook author. User functions are evaluated at query time, so A is false. |
| 8 | C | Filter as User re-queries as any site user from Desktop. Impersonation exists on Tableau Server for server administrators, not on Tableau Cloud; signing in as the user needs their password. |
| 9 | B | Catalog (lineage, External Assets, data quality warnings) and virtual connections with data policies are Data Management features. Certification, locked projects, subscriptions, alerts, custom views and comments are core. |
| 10 | B | Viewers can save custom views and subscribe to them; the subscription runs as Dana, so her filter state and any row-level security apply. Alerts need a numeric threshold; Reader is unrelated. |
| 11 | — | Model answer: an equality join on Region drops entitlement rows whose value is `All` because no store has Region = All, so Marcus has no matching rows and the RLS filter passes nothing. Fix the join design: cross-join the entitlement table to Stores with a join calculation `1 = 1` (or expand `All` into one row per region upstream) and let the calculation `[Email] = USERNAME() AND ([Entitled Region] = [Region] OR [Entitled Region] = "All")` select the rows. |
| 12 | — | Model answer: before, open the data source on the site and use the Lineage tab (or Connected Workbooks) to list the nine workbooks, the sheets that reference `Line Total` and their owners, set a data quality warning (Under maintenance, high visibility) and notify the owners. During, do not rename in place; add `Net Revenue` as a new field alongside `Line Total` and republish (overwrite) so nothing breaks, then migrate sheets to the new field. After, verify the key dashboards, remove `Line Total` only once lineage shows no references, clear the warning, and rely on revision history to restore the previous version if anything went wrong. |
