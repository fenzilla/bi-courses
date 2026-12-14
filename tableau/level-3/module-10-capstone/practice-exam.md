# Practice exam: enterprise Tableau scenarios (20 items)

**Course:** Tableau · Level 3 · Module 10 (capstone)
**Time yourself:** 40 minutes (2 minutes per item). Every item is a Meridian scenario with one best answer unless it says *choose two*.
**Topics** (two items each): published data sources · virtual connections and data policies · incremental extracts · Prep Conductor · Tableau Pulse · embedding and connected apps · REST API · Metadata API · permissions and projects · Admin Insights · TabPy. Items are tagged `[topic]`.

This is not a certification exam. Enterprise topics appear on the Server / Cloud administration path and, lightly, in the *publish and manage content* domain of the Certified Data Analyst exam; the deck's "What comes after" slide says where to look. Use this set to find which Level 3 modules to reread before your presentation. Assume the capstone platform: *Meridian Sales (Certified)* in *Meridian Analytics / Certified / Sales* (Module 7's tree; *Prod* before the migration), fed by the Conductor flow, with the regional data policy on the virtual connection *Meridian DB - Retail*.

---

## Items

**1. `[published sources]`** Three analysts are each building a store dashboard. Each has copied the Level 2 workbook and embedded the Meridian Sales model in it. Sam asks you to stop the drift. What is the first change?

A. Ask the analysts to agree on field names in a shared document
B. Publish one *Meridian Sales (Certified)* data source and have the three workbooks connect to it with **Data → Replace Data Source**
C. Merge the three workbooks into one and give each analyst a tab
D. Create a virtual connection and have each analyst build their own model on it

**2. `[published sources]`** A Creator connects to *Meridian Sales (Certified)* and sees field comments, folders and a certification badge with a note, but the field `Security Email` is missing. Lineage in Catalog still shows the column. Why?

A. The field was deleted from the extract
B. The field is hidden in the published source; hidden fields stay in the model and in lineage but are not shown in the Data pane
C. The Creator lacks the *Download* capability on the data source
D. Certification removes technical fields automatically

**3. `[virtual connections]`** The data policy condition is `USERNAME() = [Email] AND [Region] = [Store Region]`. Catherine King sees West correctly; Dana Whitfield sees no rows. What is wrong?

A. Dana is not a site user
B. The entitlement row for Dana says *All*, which never equals a Store Region; the condition needs `OR [Region] = "All"`
C. The policy column was mapped to Stores but not to Sales
D. Data policies cannot grant access to more than one region

**4. `[virtual connections]`** Which statement about a virtual connection is true? *(choose two)*

A. Its database credentials are stored once, centrally, and are not visible to data source authors
B. A data policy on it applies to every published data source and workbook that uses the connection
C. It replaces the need for extracts
D. It is available on every Tableau Cloud site without an add-on

**5. `[incremental extracts]`** *Meridian Sales (Certified)* refreshes incrementally on `Order Date`. In December, Lena's team corrects the discount on 300 order lines from July 2026 in the source files. After the next incremental refresh, what does the extract show?

A. The corrected July values, because incremental refresh re-reads changed rows
B. The old July values; incremental refresh only adds rows whose Order Date is later than the current maximum
C. Duplicate July rows, old and new
D. An error, because the source schema changed

**6. `[incremental extracts]`** The flow added `sales_2026-11.csv` (40 rows, $13,023.14) and the linked task refreshed the extract. The *00 Totals* sheet now reads 169,582 lines and $50,639,266.24. What happened?

A. The incremental refresh worked; the extra rows are the November returns
B. The November file was loaded twice (two runs, or the file copied twice into the folder), adding 80 rows and $26,046.28
C. The extract switched from incremental to full
D. The RFM script step duplicated customer rows

**7. `[Prep Conductor]`** The flow must run only after the store POS export lands at 01:00, and the extract must refresh only if the flow succeeds. Which configuration does this with the fewest moving parts?

A. Schedule the flow at 02:00 and the extract refresh at 02:30 on separate schedules
B. A Conductor schedule for the flow at 02:00 with a **linked task** that runs the extract refresh when the flow task succeeds
C. A Python script that runs both with `tableauserverclient` at 02:00
D. Run the flow manually each morning and refresh from the browser

**8. `[Prep Conductor]`** The scheduled flow fails with a schema error at the script step. `rfm_score()` now returns an extra column `Days Since Last` that was added for a test. What is the fix?

A. Remove the script step; Prep cannot output calculated columns
B. Update `get_output_schema()` to declare the new column with its type, because Prep validates the returned DataFrame against that schema before running
C. Change the connection type from TabPy to Rserve
D. Convert the aggregate step to a join

**9. `[Pulse]`** Dana's Pulse digest shows October 2026 revenue of $786,398.48 but no goal line. Lena says the target for October was $823,556. Where does the goal belong?

A. In the workbook as a reference line; Pulse reads it from there
B. In the metric definition, where a goal can be a fixed value or come from a measure such as SUM(Target Revenue) on the same source
C. In Dana's digest settings
D. Pulse does not support goals; use a data-driven alert

**10. `[Pulse]`** The five Meridian metrics are defined on *Meridian Sales (Certified)*, which carries the regional data policy. Kari Anderson follows Revenue. What does her digest show?

A. Company revenue, because Pulse bypasses row-level security
B. Mountain-region revenue only, because Pulse computes the metric as the follower, so the policy applies
C. An error, because Pulse cannot use secured sources
D. Nothing, until Kari is made a site administrator

**11. `[embedding / connected apps]`** The board portal embeds the Overview with the Embedding API v3 and a connected-app JWT. The viz loads for you but the board's service account gets *"The token is invalid"*. Which claim is the most likely culprit?

A. `aud` is set to the site name instead of `"tableau"`
B. `scp` contains `tableau:views:embed`
C. `exp` is five minutes in the future
D. `jti` is a fresh UUID

**12. `[embedding / connected apps]`** The embedded Overview must respect the regional data policy for the signed-in portal user. Which design is correct?

A. Pass the user's region as a `<viz-filter>` on Region
B. Issue the JWT with `sub` set to that user's Tableau site username so the policy's `USERNAME()` resolves to them; the filter control is a convenience, not security
C. Embed the Public version and filter in JavaScript
D. Use the Public URL with `?Region=West`

**13. `[REST API]`** `refresh_export_tag.py --refresh` is run by cron at 06:30. The refresh job fails on the site, but cron reports success and the stale PDF is published to the portal. What is missing from the script?

A. A longer timeout
B. `server.jobs.wait_for_job(job)` after `datasources.refresh`, which raises on failure so the script exits non-zero before the export step
C. A `--dry-run` flag
D. Signing in with a username and password instead of a PAT

**14. `[REST API]`** Sam reviews the script and finds `TSC.PersonalAccessTokenAuth("sam-pat", "a1b2c3…", site_id="meridian")` in the source. What should change? *(choose two)*

A. Nothing; the file is in a private repository
B. Read the token name and secret from environment variables and document the variable names in the header
C. Revoke the exposed token on the site and create a new one
D. Switch to a password, which is easier to rotate

**15. `[Metadata API]`** Before renaming `Line Total` to `Revenue` in the certified source, you want every sheet that uses it. Which query is closest?

A. `GET /api/3.x/sites/<site>/datasources/<id>` with `fields=_all_`
B. A GraphQL query on `publishedDatasources(filter: {name: "Meridian Sales (Certified)"}) { fields(filter: {name: "Line Total"}) { downstreamSheets { name workbook { name } } } }`
C. `tabcmd get "/views/Overview.pdf"`
D. The Jobs page filtered by data source

**16. `[Metadata API]`** The lineage result lists the capstone workbook and five metric definitions downstream of the certified source, but not the Module 3 lab workbook you know still exists. Which explanation fits?

A. The Module 3 workbook uses an embedded copy of the data source, so it is not downstream of the published one
B. The Metadata API only returns certified content
C. Workbooks in the Sandbox project are hidden from GraphQL
D. The query needs `isCertified: true`

**17. `[permissions]`** The project tree is *Meridian Analytics → Certified, Sandbox, Archive* (Module 7). Which setting ensures that a workbook moved from Sandbox/Sales to Certified/Sales takes Certified's permissions and that an owner cannot loosen them afterwards?

A. Set each workbook's permissions by hand after moving
B. **Lock content permissions** on Certified (Locked to the project, including nested), with permission rules set at the project level for groups
C. Make every analyst a project leader on Certified
D. Publish everything to the Default project

**18. `[permissions]`** Catherine King cannot open the Executive workbook. She is a Viewer, has an entitlement row for West, and the workbook has a permission rule granting *View* to the group *Meridian Viewers*. What is the most likely cause?

A. Viewers cannot open workbooks with row-level security
B. Catherine is not a member of the *Meridian Viewers* group; site role allows the capability, the group rule grants it, and she needs both
C. The entitlement table must also list the workbook name
D. Her Viewer licence has expired

**19. `[Admin Insights]`** Sam wants a list of workbooks nobody has opened in 90 days before the lifecycle policy tags them. Which Admin Insights source answers it most directly?

A. *TS Users*, filtered by last login
B. *TS Events* (or *Viz Load Performance*), aggregated to the last view event per workbook, joined to *Site Content* for workbooks with no event in the window
C. *Groups*, filtered by membership date
D. The Jobs page, filtered by refresh status

**20. `[TabPy]`** The churn-risk sheet calls `SCRIPT_REAL("return tabpy.query('churn_score', _arg1, _arg2, _arg3)['response']", AVG([Recency Days]), AVG([Frequency]), AVG([Monetary]))` with Customer ID on Rows. Every customer shows the same score, 0.5222. What is wrong?

A. TabPy is returning the mean because the function is deployed incorrectly
B. The table calculation's Compute Using is set to *Table (down)* so the whole column is sent as one partition and a single aggregated value comes back for all rows; set Compute Using to *Customer ID* (or address by Customer ID with no partitioning so one call carries all rows and returns one value per row)
C. Recency, Frequency and Monetary are strings
D. `SCRIPT_REAL` cannot return more than one value

---

## Answer key

| # | Answer | Explanation |
|---|---|---|
| 1 | **B** | A published data source is the product; three workbooks connect to one model, and Replace Data Source repoints them without a rebuild. A virtual connection (D) is the layer below; it does not stop three people modelling differently (M01). |
| 2 | **B** | Hidden fields remain in the model, in extracts and in lineage; they are only removed from the Data pane. Certification changes nothing in the schema (M01). |
| 3 | **B** | The entitlement table has two *All* rows (Dana, Marcus). An equality condition drops them; the policy condition needs `OR [Region] = "All"`. The Module 1 code slide shows the exact condition. |
| 4 | **A, B** | Central credentials and one data policy for every dependent source are the two reasons virtual connections exist. They do not replace extracts (sources on a VC can still extract) and they require the Data Management add-on (M01). |
| 5 | **B** | Incremental refresh appends rows whose incremental field exceeds the current maximum; edits to history are not seen. That is why the capstone's schedule has a monthly full refresh as a safety net (M01, walkthrough Part 5). |
| 6 | **B** | 169,582 − 169,502 = 80 = 2 × 40 and $26,046.28 = 2 × $13,023.14: the November file was processed twice. Returns are a separate table and never add order lines. Check distinct months and the Jobs page; fix with a full refresh (runbook incident 2). |
| 7 | **B** | A linked task in Prep Conductor chains the extract refresh to the flow's success; separate schedules (A) race, and (C) works but is a second system to operate (M02, options table decision 2). |
| 8 | **B** | Prep calls `get_output_schema()` first and rejects a DataFrame whose columns differ from it. Every output column must be declared with a `prep_*` type (M02 snippet `rfm_score.py`). |
| 9 | **B** | Goals live in the metric definition and may be a constant or a measure from the source, which is how Lena's targets become the goal (M06). Reference lines (A) are workbook objects; alerts (D) are a different feature. |
| 10 | **B** | Pulse evaluates the definition for each follower, so a secured source gives Kari Mountain-only revenue. The capstone's decision 5 moves the executive metrics to an unsecured copy in a locked `Certified/Executive` sub-project for exactly this reason (M06, walkthrough Part 2). |
| 11 | **A** | For connected apps the `aud` claim must be the literal `tableau`. The other three claims are described correctly (M05). |
| 12 | **B** | Security comes from identity: the JWT's `sub` is the site user, `USERNAME()` resolves to them and the data policy filters. A filter (A, D) can be removed by the viewer; Public (C) has no identity (M05, M01). |
| 13 | **B** | `datasources.refresh` returns a job immediately; without `wait_for_job` the script proceeds and exits 0. `wait_for_job` raises on failure, giving the non-zero exit the scheduler needs (walkthrough Part 5.2; rubric E2). |
| 14 | **B, C** | A secret in source is compromised the moment it is committed: rotate it, then read it from the environment. A private repo (A) is not a control; passwords (D) are harder to scope and rotate than PATs (brief constraint 3; rubric F4). |
| 15 | **B** | The Metadata API is the lineage query surface; `downstreamSheets` on a field gives exactly the sheets using it. The REST datasource endpoint (A) returns metadata about the asset, not its consumers (M05; walkthrough Part 3.4). |
| 16 | **A** | Lineage follows the published asset. A workbook with its own embedded copy of the model is a separate, duplicate source and shows no edge to the certified one, which is itself a governance finding (M01, M07). |
| 17 | **B** | Locked projects apply the project's rules to all content and prevent owners from changing them; content moved in inherits them (M07). |
| 18 | **B** | Permission = site role allows it **and** a rule grants it. Site role Viewer allows View; the rule grants it to a group she is not in. Row-level security (A, C) is about rows, not access to the workbook (M07). |
| 19 | **B** | *TS Events* holds view events per user and content; the last view per workbook, outer-joined to *Site Content*, yields the never-viewed and stale list. On the Module 7 sample, 12 of 40 items are stale at 90 days as of 2026-11-19 (M07; walkthrough Part 5). |
| 20 | **B** | `SCRIPT_` functions are table calculations: addressing decides how rows are batched and how many values return. Addressed so that each partition is one customer, or addressed across all customers with one value returned per row, the scores differ per customer; the wrong addressing collapses them to one value (M08; rubric D2 Developing case). |

**Scoring yourself:** 17–20 you are ready to present; 13–16 reread the modules named in the items you missed; below 13 reread Modules 01, 05 and 07 before the presentation.
