# Module 05 knowledge check: Extensions, embedding and APIs

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains *Publish and manage content* and *Connect to and transform data*).

1. Which Tableau surface runs **inside** a dashboard zone and can read the marks a user has selected on a neighbouring worksheet?
   - A. Embedding API v3
   - B. Extensions API
   - C. REST API
   - D. VizQL Data Service

2. True or false: a sandboxed dashboard extension can send the data it reads to a web service on the internet.

3. In a `.trex` manifest, what does the `<source-location><url>` element contain?
   - A. The URL of the Tableau site the extension may run on
   - B. The URL of the web page Tableau loads into the extension zone
   - C. The URL of the Extension gallery entry
   - D. The URL Tableau posts selection events to

4. **[TDA]** An analyst wants the Executive dashboard to appear inside the company intranet, and intranet users must not be asked to sign in to Tableau again. Which combination achieves this?
   - A. A `<tableau-viz>` element with `toolbar="hidden"` and the user's Tableau password in the URL
   - B. A `<tableau-viz>` element whose `token` attribute carries a connected-app JWT minted on the intranet server for the signed-in user
   - C. An `<iframe>` of the Share link with `?:embed=yes`, relying on the Tableau session cookie
   - D. A personal access token in the page's JavaScript

5. What is the maximum lifetime (`exp`) Tableau accepts for a connected-app direct-trust JWT?
   - A. 60 seconds
   - B. 10 minutes
   - C. 24 hours
   - D. Whatever the connected app's settings specify

6. In the Embedding API v3, a dashboard's `activeSheet` exposes a `worksheets` collection. Why does the lab's Region control loop over it?
   - A. Filters are applied per worksheet, so each sheet on the dashboard needs its own `applyFilterAsync`
   - B. Dashboards cannot be filtered at all
   - C. The loop is needed to find the dashboard's title
   - D. `applyFilterAsync` only exists on the last worksheet

7. **[TDA]** Which `tableauserverclient` call starts an extract refresh of a published data source, and what does it return?
   - A. `server.datasources.update(ds)`; returns the refreshed DatasourceItem
   - B. `server.datasources.refresh(ds)`; returns a JobItem for an asynchronous job
   - C. `server.jobs.create("refresh", ds.id)`; returns `True`
   - D. `server.schedules.run_now(ds)`; returns the new extract file

8. True or false: the Metadata API is called by sending a GraphQL query to a single endpoint, `/api/metadata/graphql`, authenticated with the same token a REST sign-in returns.

9. Tomás asks: "If I rename `Line Total` in the certified data source, which calculations break?" Which query shape answers that?
   - A. `publishedDatasources { downstreamWorkbooks { name } }`
   - B. `columnFields(filter: {name: "Line Total"}) { referencedByCalculations { name formula } }`
   - C. `workbooks { owner { username } }`
   - D. A REST call to `/sites/{id}/datasources/{id}/connections`

10. **[TDA]** Lena's finance system needs the certified revenue by region as JSON every night, respecting the data source's row-level security, with no chart rendered. Which approach is correct?
    - A. `tabcmd export` of the Executive dashboard as PNG, then OCR
    - B. Download the extract with the REST API and query the `.hyper` locally with the Hyper API
    - C. POST a query naming the published data source's LUID to the VizQL Data Service with a REST session token
    - D. Open the dashboard in a headless browser and scrape the tooltip

11. A webhook is registered for `DatasourceRefreshSucceeded`. Which statement about the payload Tableau sends is true?
    - A. It contains the refreshed data as CSV
    - B. It identifies the resource (name and LUID), the event type, the site and a timestamp, and nothing about the data itself
    - C. It is signed with the connected app secret
    - D. It is sent to any URL, including `http://localhost`

12. **Scenario.** Sam finds a personal access token hard-coded in `embed/index.html` on the intranet server, placed there by a developer "so the dashboard would load without a login". Explain in 2–3 sentences what is wrong and what the design should be instead.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Only the Extensions API runs inside a dashboard object and can call `getMarksAsync` on the dashboard's worksheets; embedding wraps a viz from outside, REST and VDS never see a browser. |
| 2 | False | Sandboxed extensions are hosted by Tableau and cannot make network calls, which is why admins allow them by default; only network extensions can send data out. |
| 3 | B | `source-location/url` is the page Tableau loads into the zone; HTTPS is required except `localhost` in Desktop. |
| 4 | B | Connected apps (direct trust) sign the viewer in silently with a short-lived JWT minted server-side; passwords in URLs and PATs in pages leak credentials, and session cookies fail under third-party-cookie blocking. |
| 5 | B | Tableau rejects `exp` more than 10 minutes ahead; the lab uses 5 and a unique `jti`. |
| 6 | A | A dashboard is a sheet made of worksheets and filters are worksheet-level, so the control applies `applyFilterAsync("Region", [value], FilterUpdateType.Replace)` to each. |
| 7 | B | `refresh()` queues a backgrounder job and returns a JobItem; `server.jobs.wait_for_job(job)` blocks until it finishes. |
| 8 | True | One endpoint, one JSON body with the query string, `X-Tableau-Auth` header from a REST sign-in. |
| 9 | B | `columnFields` finds the column by display name and `referencedByCalculations` follows the reverse edge to every calculated field whose formula uses it. |
| 10 | C | VDS queries the published data source directly and applies permissions and RLS for the signed-in user; the others produce pictures or bypass governance. |
| 11 | B | Webhook payloads are small notifications (resource, event_type, resource_name, resource_luid, site_luid, created_at); destinations must be HTTPS and payloads are not signed, so verify via REST. |
| 12 | — | Model answer: a PAT is a long-lived credential with the owner's full site permissions, and anything in a web page is readable by every visitor, so the token can be used to download every workbook and manage users; PATs also do not authenticate `<tableau-viz>` at all. The page should carry a connected-app JWT minted on the server per page load (`exp` ≤ 10 min, unique `jti`, `sub` = the real viewer), with the connected app secret kept server-side and the intranet host on the app's domain allowlist; the PAT should be revoked in My Account Settings immediately. |

**Certification mapping.** Questions 4, 7 and 10 map to the Tableau Certified Data Analyst domain *Publish and manage content* (publish and share content, schedule and manage extract refreshes, manage data sources and credentials) and the platform-knowledge expectation that governed data is consumed through published sources rather than exports.
