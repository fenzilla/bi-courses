# Lab 05: Extensions, embedding and APIs

**Course:** Tableau · Level 3 · Module 05
**Time:** 90 minutes (six short parts, A–F; every part has an offline path)
**Stakeholder request:** Priya Natarajan, Head of E-commerce, asks: "Put Dana's Executive dashboard inside our admin portal, filtered to whatever region the manager picks, without a second login." Sam Kowalczyk adds: "And script the Monday PDF, the extract refresh and the new-hire onboarding so nobody clicks through the site at 7 a.m." Tomás Reyes wants to know what breaks if he renames `Line Total`, and Lena Okafor wants revenue by region as numbers, not a picture.
**You will build:** an embed page with a Region control and an event log, a connected-app JWT minter, a `tableauserverclient` admin script, two Metadata API GraphQL queries, a VizQL Data Service query, a three-file dashboard extension, and a webhook registration, all runnable offline with `--dry-run`.
**Start from:** `Meridian-L3-M04.twbx` (Desktop, Part E only) and the published content from Modules 1 and 2 on your Tableau Cloud site (Parts A–D and F, full mode). See *Rejoining* below.
**Save as:** `Meridian-L3-M05.twbx` plus your copy of `snippets/` with its `out/` folder.

## Before you start

- Files needed: everything in `tableau/level-3/module-05-extensions-embedding-apis/snippets/`. Copy the folder somewhere you can edit it (for example `~/meridian-l3/m05/snippets`).
- Software: Python 3.10+ with `requests` (`pip install requests`); optional for full mode `pip install PyJWT tableauserverclient`. Tableau Desktop 2025.x for Part E. A browser.
- Tableau Cloud site (full mode only): the **Meridian Analytics → Prod** project (Module 1), the certified published data source **Meridian Sales (Certified)** (Module 1), the Level 2 capstone workbook published to Prod as **Meridian Executive Analytics** with the **Executive** dashboard, and the group **Meridian Viewers** (Level 2 Module 11). You need a **Site Administrator Creator** or **Site Administrator Explorer** role for Parts B (users, groups) and F (webhooks).
- Concepts from the lecture this lab exercises, in deck order: the surface map (slides "Surface map (1): in the browser and in the data", "Surface map (2): the management plane"), extensions ("How an extension comes to life", "The manifest: manifest.trex (abridged)", "Reading the selection: app.js", "Sandboxed vs network extensions", demo "Demo: a local extension in two minutes"), Embedding API v3 and connected apps ("The web component", "Attributes and methods you will actually use", "Connected apps: direct trust vs OAuth 2.0 trust", "Minting the JWT in Python", "Limits and gotchas"), `tableauserverclient` ("tableauserverclient: sign in, list, download", "Refresh, groups, permissions"), Metadata API ("Metadata API: everything downstream of the certified source", "Metadata API: which calculations use Line Total?"), VizQL Data Service ("VizQL Data Service: numbers without a viz"), webhooks ("Webhook: refresh succeeded → Monday PDF", "Creating a webhook and what Tableau sends"), security ("Security rules for the keys you made today").
- Run every Python script as `python3 -I <script> --dry-run` first. The `-I` flag stops Python importing stray files from the current folder. Dry-run never opens a network connection and never needs a secret.

### Two ways to do this lab

| Mode | What you need | What you get |
|---|---|---|
| **Dry-run (everyone)** | Python 3, a browser, Tableau Desktop for Part E | Every script prints the requests it would send and writes sample outputs to `out/`. All checkpoints below are stated for dry-run. |
| **Full (Cloud site)** | The site content listed above, a PAT, a connected app | The same scripts run for real. Where the full-mode result should differ from the dry-run sample, the step says so. |

Do the dry-run of every part first, then go back and run full mode for the parts your site supports.

### Rejoining if you don't have the previous files

- **No `Meridian-L3-M04.twbx`:** open Tableau Desktop, connect to `shared-data/data/L1-core/sales_all.csv`, add `products.csv` (relate on `ProductID`) and `stores.csv` (relate on `StoreID`). That is enough for Part E, which needs only `Category` and `Line Total`.
- **Level 2 capstone not in `Prod`:** Level 2 Module 11 published it to `Dev`. Publish `Meridian-L2-Capstone.twbx` to `Meridian Analytics / Prod` as **Meridian Executive Analytics** (sheets as tabs) so Part A's URL matches, or point `VIEW` at wherever your copy lives.
- **No published content on Cloud:** do every part in dry-run. For Part A's page, publish `Meridian-L2-Capstone.twbx` (or any workbook with a dashboard that has a `Region` field) to Tableau Public and use the Public fallback.

### Environment variables (full mode only)

Create a personal access token: in Tableau Cloud click your initials → **My Account Settings** → **Personal Access Tokens** → name it `automation` → **Create new token** → copy the secret once. Then in a terminal:

```bash
export TABLEAU_SERVER=https://10ax.online.tableau.com   # your pod
export TABLEAU_SITE=meridian                            # the part after /t/ in any link to your site
export TABLEAU_PAT_NAME=automation
export TABLEAU_PAT_SECRET='paste-the-secret-here'       # never commit this
```

---

## Part A: embed the Executive dashboard (≈20 min)

Deck slides "The web component" to "Limits and gotchas". Priya's portal page is `snippets/embed/index.html`; the token minter is `snippets/embed/make_jwt.py`.

### A1. Open the page as shipped

1. In a terminal, `cd` into your copy of `snippets/embed` and run `python3 -m http.server 8080`.
2. Open `http://localhost:8080/index.html` in a browser.
3. Read the header line. It should say **Edit SERVER / VIEW / TOKEN at the top of the module script, then reload.** and the log box should show one line saying no view is configured yet.

> ✅ **Checkpoint A1:** the page loads with the title *Meridian Outfitters · Executive dashboard*, a Region drop-down with six options (All regions, West, Mountain, Central, East, Online), an Export PDF button and the amber status message. Nothing is broken; the page is waiting for a URL.

### A2. Point it at a dashboard

**Tableau Public fallback (no site):**

4. In Tableau Desktop open `Meridian-L2-Capstone.twbx` and choose **Server → Tableau Public → Save to Tableau Public As…**. Sign in, name it `Meridian Executive Lab`, untick *Show sheets as tabs* if asked, and save. In the Public page that opens, click **Share** and copy the link; it looks like `https://public.tableau.com/views/MeridianExecutiveLab/Executive?:language=en-US&...`.
5. Open `index.html` in a text editor. In the block marked **CONFIGURE ME**, keep `SERVER = "https://public.tableau.com"`, set `VIEW` to your link **with everything from `?` onward removed**, and leave `TOKEN = ""`.

**Tableau Cloud (full mode):**

4. In Tableau Cloud open **Meridian Analytics → Prod → Meridian Executive Analytics → Executive**, click **Share**, **Copy Link**. Remove everything from `?` onward. It looks like `https://10ax.online.tableau.com/t/meridian/views/MeridianExecutiveAnalytics/Executive`.
5. In `index.html` set `SERVER` to your pod (`https://10ax.online.tableau.com`), `VIEW` to that link, and leave `TOKEN = ""` for now. Reload: Tableau will ask you to sign in inside the frame, because there is no token yet. Sign in once to prove the URL is right. Part A3 removes that login.

6. Reload the page. Wait for the status to change from *loading…* to **ready**. The log should show a line beginning `loaded "Executive" (dashboard)`.
7. Choose **West** in the Region drop-down. Every sheet on the dashboard that has a `Region` field re-renders; the log shows `Region = West` and a `filterchanged` line per sheet. Sheets without a Region field log a one-line error and are skipped, which is expected.
8. Click a mark on any chart. The log shows `markselectionchanged on "<sheet>": 1 mark(s)` followed by the mark's formatted values.
9. Click **Export PDF**. Tableau's own PDF dialog opens even though the toolbar is hidden; cancel it.

> 📷 _Screenshot: the embed page with the Executive dashboard filtered to West, and three log lines: loaded, Region = West, markselectionchanged._

> ✅ **Checkpoint A2:** with Region = West the dashboard's revenue KPI shows the West figure for its period; the all-years West total in the data is **$9,223,765.26**, and the whole dashboard with *All regions* returns to **$50,613,219.96** all-years revenue (the capstone KPI is YTD, so read the trend sheet's all-years tooltip or temporarily clear the date filter to compare). The log records at least one `markselectionchanged` event.

### A3. Mint a connected-app JWT

10. Dry-run first, from `snippets/embed`:

```bash
python3 -I make_jwt.py --dry-run --user catherine.king@meridianoutfitters.example
```

> ✅ **Checkpoint A3:** the output shows a header with `"alg": "HS256"`, `"kid": "<secret-id>"`, and claims with `"aud": "tableau"`, `"sub": "catherine.king@meridianoutfitters.example"`, a fresh `jti`, an `exp` five minutes ahead, and `scp` containing `tableau:views:embed`. If PyJWT is missing the script says so and still succeeds; dry-run needs nothing.

**Full mode (Cloud):**

11. In Tableau Cloud go to **Settings → Connected Apps → New Connected App → Direct Trust**. Name it `Meridian portal`, set **Domain allowlist** to `http://localhost:8080` (choose the option that lets you enter specific domains), set the access level to all projects, click **Create**, then **Generate New Secret**. Copy the **Client ID**, **Secret ID** and **Secret Value**. Enable the app (its toggle or menu item).
12. Export them as `TABLEAU_CA_CLIENT_ID`, `TABLEAU_CA_SECRET_ID`, `TABLEAU_CA_SECRET` and run `python3 -I make_jwt.py --user <your own site username>`. Copy the printed token.
13. Paste it into `TOKEN = "..."` in `index.html` and reload **within 10 minutes**. The dashboard loads with no login prompt.
14. Mint a second token with `--user catherine.king@meridianoutfitters.example` (she must exist on your site from Level 2 Module 11 and the RLS data source must be in use). Reload with it: the dashboard shows West only, without touching the Region control. That is row-level security following `sub`.

**Why direct trust works:** your server and Tableau share one secret. Your server signs a token naming the user; Tableau checks the signature with the same secret, so a valid token proves the request came from a trusted app, and the `sub` claim decides who the viewer is. The browser never sees the secret, only a token that dies in ten minutes.

---

## Part B: admin chores with tableauserverclient (≈15 min)

Deck slides "tableauserverclient: sign in, list, download" and "Refresh, groups, permissions". Script: `snippets/tsc_admin.py`.

15. From your `snippets` folder:

```bash
python3 -I tsc_admin.py --dry-run
```

16. Read the output top to bottom. Each `[step]` line is the REST request the script would send, in the order the lecture taught: sign in, list, PDF, refresh, user and group, permissions, sign out.
17. Open `out/workbooks.json` and `out/permissions.json` in your editor. The first is a list of three workbook objects; the second is a list of three permission rules.

> ✅ **Checkpoint B (dry-run):** the list shows **3** workbooks in Prod (`Meridian Executive Analytics`, `Meridian Store Performance`, `Meridian Design System`), the Executive workbook has **5** views, the refresh job id ends in `a505`, and the permissions table has **3** rules with `Meridian Viewers` holding `Read=Allow`. `out/executive.pdf` exists and is a 100-byte placeholder.

**Full mode:**

18. `pip install tableauserverclient`, confirm the four `TABLEAU_*` variables are exported, then run `python3 -I tsc_admin.py --skip-refresh` first. Open `out/executive.pdf`: it is the real A4 landscape rendering of the Executive dashboard.
19. Run `python3 -I tsc_admin.py` (without `--skip-refresh`). The script blocks on `wait_for_job` while the backgrounder refreshes the certified extract; in Tableau Cloud open the site's **Jobs** page to watch it. `finish_code=0` means success.
20. In Tableau Cloud open **Groups → Meridian Viewers**: `priya.natarajan@meridianoutfitters.example` is now a member with site role Viewer.

> ✅ **Checkpoint B (full):** your Prod workbook list matches what the site shows; the PDF opens; the Jobs page shows a completed extract refresh; Priya is in Meridian Viewers. The permission rules printed match the project's **Permissions** dialog (Level 2 Module 11 gave Meridian Viewers the *View* template).

---

## Part C: lineage with the Metadata API (≈15 min)

Deck slides "Metadata API: everything downstream of the certified source" and "Metadata API: which calculations use Line Total?". Files: `snippets/metadata_query.graphql`, `snippets/metadata_query.py`.

21. Open `metadata_query.graphql` and read both operations. `DownstreamOfCertified` starts at the published data source and walks `downstreamWorkbooks → sheets / dashboards`. `CalcsUsingLineTotal` starts at the column and walks `referencedByCalculations`.
22. Run the dry-run:

```bash
python3 -I metadata_query.py --dry-run
```

> ✅ **Checkpoint C (dry-run):** C1 lists **3 workbooks and 16 sheets** downstream of *Meridian Sales (Certified)*, two in Prod and one, *Inventory aging (scaffold)*, in Dev; C2 lists **7** calculated fields that reference `Line Total`, five in the published source (Revenue, Margin, Margin %, Order Value (FIXED), Customer Lifetime Revenue) and two in a workbook's embedded copy (Rolling 12M, Online Share). `out/metadata_downstream.json` and `out/metadata_calcs.json` are valid JSON in the API's response shape.

**Full mode:**

23. Run `python3 -I metadata_query.py`. Your numbers will differ from the sample: you see the workbooks *you* published against the certified source and the calculations *you* wrote in Modules 1–4. Compare C1 against the data source's **Lineage** tab in Tableau Cloud (Data Management) or its **Connected Workbooks** tab (no add-on): the workbook names must agree.
24. Add `fields { name }` under `downstreamWorkbooks` in the first query, re-run, and see every field each workbook uses. This is the query Tomás runs before renaming anything.

If the API returns an error about the Metadata API being disabled, you are on Tableau Server and an administrator must run `tsm maintenance metadata-services enable`. Tableau Cloud has it on.

---

## Part D: numbers without a viz, from the VizQL Data Service (≈10 min)

Deck slide "VizQL Data Service: numbers without a viz". Script: `snippets/vds_query.py`.

25. Run the dry-run:

```bash
python3 -I vds_query.py --dry-run
```

26. Read the printed request body: `datasource.datasourceLuid`, then `query.fields` with `Region` as a dimension and `Line Total` aggregated with `SUM`, aliased `Revenue`, sorted descending.

> ✅ **Checkpoint D:** five rows in this order with these values: **Online 21,886,208.83 · West 9,223,765.26 · East 8,720,854.58 · Central 6,130,369.16 · Mountain 4,652,022.13**, total **50,613,219.96**, every row marked `OK`. These are REFERENCE_NUMBERS "Revenue by region (all years)". `out/vds_region_revenue.json` holds the same rows.

**Full mode:**

27. Run `python3 -I vds_query.py`. The script finds the data source's LUID via REST, posts the query and checks each region against the reference values. All five should print `OK`. If a region is missing or the total is lower, the signed-in user is restricted by the data policy or RLS filter from Module 1: that is governance working, not a bug. Sign in as a user who sees `All` (Marcus or Dana in `security_region_access.csv`) to see every region.
28. Edit `QUERY` in the script to add the commented `filters` block (last year only) and re-run; compare with the 2025 regional values in REFERENCE_NUMBERS (Online $5,393,310.76 and so on) if your filter resolves to 2025, remembering the data ends 2026-10-31.

---

## Part E: a dashboard extension (≈20 min)

Deck slides "How an extension comes to life" to "Sandboxed vs network extensions" and the demo "A local extension in two minutes". Files: `snippets/extension/manifest.trex`, `index.html`, `app.js`.

29. Validate the manifest as XML before Tableau sees it:

```bash
python3 -I -c "import xml.dom.minidom; xml.dom.minidom.parse('extension/manifest.trex'); print('manifest OK')"
```

30. In a terminal, `cd` into `snippets/extension` and run `python3 -m http.server 8765`. Leave it running. Open `http://localhost:8765/index.html` in a browser: you see the two tiles reading 0 and 0.00 and the status *Waiting for the dashboard…* (outside Tableau, initialization never completes; that is expected).
31. In Tableau Desktop open `Meridian-L3-M04.twbx`. Create a new worksheet: drag **Category** to Rows and **Line Total** to Columns. Sort descending. Rename the sheet exactly **Category bar** (double-click the tab). The JavaScript looks the sheet up by this name.
32. **Dashboard → New Dashboard**. Set the size to **Automatic**. Drag **Category bar** onto the dashboard.
33. In the **Objects** pane (bottom left) drag **Extension** onto the dashboard, below the chart. The **Add an Extension** dialog opens.
34. Click **Access Local Extensions** (bottom of the dialog), browse to `snippets/extension/manifest.trex`, **Open**.
35. Tableau shows the extension's name, author and URL and asks you to allow it. Click **OK** / **Allow**. The zone fills with the Selection Summary page and its status changes to *Listening to "Category bar". Select some bars.*
36. Hold **Ctrl** (Cmd on Mac) and click the **Water Sports** and **Camping** bars.

> 📷 _Screenshot: the dashboard with Category bar on top, two bars highlighted, and the extension zone reading 2 marks selected and 27,315,569.76._

> ✅ **Checkpoint E:** the extension shows **2** marks selected and **27,315,569.76** (Water Sports $19,838,886.94 + Camping $7,476,682.82). Select all seven bars: **7** and **50,613,219.96**. Click an empty area to deselect: **0** and **0.00**.

37. Rename the dashboard **Extension test** and save the workbook as `Meridian-L3-M05.twbx`. The extension is stored by its manifest; the page itself must be served when the dashboard is opened.

What you could not do: publish this to Tableau Cloud as is. Network extensions on Cloud must be served over HTTPS from a host the site allowlists (**Settings → Extensions**), and `localhost` is only honoured by Desktop. Sam's path to production is to host the three files on an internal HTTPS server and add that URL to the allowlist.

---

## Part F: a webhook for the certified refresh (≈10 min)

Deck slides "Webhook: refresh succeeded → Monday PDF" and "Creating a webhook and what Tableau sends". Script: `snippets/webhook.py`.

38. Run the dry-run:

```bash
python3 -I webhook.py --dry-run --url https://hooks.meridianoutfitters.example/tableau/7f3a9c
```

39. Read the two JSON blocks: the **create request** (name, event `DatasourceRefreshSucceeded`, HTTPS destination) and the **payload** Tableau would deliver (resource type, event, data source name and LUID, site LUID, timestamp).

> ✅ **Checkpoint F:** `out/webhook_request.json` has `"event": "DatasourceRefreshSucceeded"` and a `"method": "POST"` destination whose URL starts with `https://`; `out/webhook_sample_payload.json` has `"resource": "DATASOURCE"` and `"resource_name": "Meridian Sales (Certified)"`. The script refuses an `http://` URL.

**The receiver (describe; do not deploy in this lab).** Sam's receiver is a small HTTPS service, for example a cloud function or a 30-line Flask app behind a tunnel, that:

1. accepts `POST /tableau/<random-segment>` and rejects any other path (the random segment is the shared secret; Tableau webhooks do not sign payloads);
2. returns `200` immediately, before doing any work, because Tableau times out slow receivers and disables a webhook after repeated failures;
3. reads `resource_luid` from the payload and ignores events for any other data source;
4. confirms the refresh really happened by calling the REST API for the data source's `updatedAt` (never trust the payload alone);
5. runs step 2 of `tsc_admin.py` (render the Executive view to PDF) and delivers the file to Dana;
6. logs the event for the audit trail. A second webhook on `DatasourceRefreshFailed` posts to Sam's on-call channel instead.

**Full mode (optional, needs a public HTTPS endpoint):** `python3 -I webhook.py --url https://<your-endpoint>` creates the webhook and asks Tableau to send a test payload; `--list` shows it; `--delete <id>` removes it when you are done so your trial site does not keep calling a dead URL.

---

## Wrap-up

- Save `Meridian-L3-M05.twbx` and keep your `snippets/` folder with `out/`.
- What you built: an embed page with a filter control and event log plus a JWT minter; a TSC admin script for listing, PDF, refresh, group membership and permissions; two GraphQL lineage queries; a VDS query validated against reference numbers; a three-file extension; a webhook registration and receiver design.
- What's next: Module 6, Pulse and AI, defines metrics on the same certified source; Module 10's capstone reuses `embed/index.html` as the delivery page and `tsc_admin.py` as the automation component.

## Stretch goals

1. **Server-side filtering in TSC.** Replace the Python comprehension in `tsc_admin.py` step 1 with a `RequestOptions` filter so the server returns only Prod workbooks. *Answer:* `opts = TSC.RequestOptions(); opts.filter.add(TSC.Filter(TSC.RequestOptions.Field.ProjectName, TSC.RequestOptions.Operator.Equals, "Prod")); prod = list(TSC.Pager(server.workbooks, opts))`. In dry-run the output is unchanged; in full mode the request shows `?filter=projectName:eq:Prod`.
2. **Region filter in VDS.** Add a filter so the VDS query returns only physical stores. *Answer:* in `QUERY` add `"filters": [{"field": {"fieldCaption": "Region"}, "filterType": "SET", "values": ["West", "Mountain", "Central", "East"], "exclude": false}]`; the total becomes $28,727,011.13 (grand total minus Online $21,886,208.83).
3. **Extension writes back to a parameter.** Add a parameter `Selected Revenue` (Float) to the workbook, show it on a Text sheet, and in `app.js` after computing `sum` call `tableau.extensions.dashboardContent.dashboard.findParameterAsync("Selected Revenue").then(p => p.changeValueAsync(sum))`. *Answer:* selecting Water Sports + Camping sets the parameter to 27315569.76 and the Text sheet updates; this is how extensions drive the rest of a dashboard.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Embed frame is blank; browser console says the domain is not allowed | Connected app's domain allowlist does not include `http://localhost:8080` | Edit the connected app in **Settings → Connected Apps**, add the exact origin including scheme and port |
| Embed frame shows a Tableau login or "token expired" | `TOKEN` older than its `exp` (10 min max), reused `jti`, or `sub` user not on the site | Mint a new token with `make_jwt.py` and reload; check the user exists with a licence |
| `applyFilterAsync` logs "no Region field" for every sheet | The dashboard's sheets use a differently named field (e.g. `Store Region`) | Change `"Region"` in `index.html` to the field name shown in the viz's filter shelf |
| `tsc_admin.py`: `401 Signin Error` | Wrong PAT secret, expired PAT (15 days unused), or `TABLEAU_SITE` not the content URL | Recreate the PAT; `TABLEAU_SITE` is the segment after `/t/`, not the site's display name |
| `tsc_admin.py`: `403` on users or groups | Service account is not a site administrator | Use a Site Administrator Explorer/Creator account for Part B, or skip step 4 |
| `metadata_query.py`: `errors` about unknown field `referencedByCalculations` | Older Server metadata schema | Replace with a query on `calculatedFields { name formula fields { name } }` and filter client-side for `Line Total` |
| `vds_query.py`: `404` or `405` on `vizql-data-service` | Tableau Server before 2025.1, or VDS not enabled | VDS needs Cloud or Server 2025.1+; use the dry-run checkpoint |
| Extension zone stays blank or says "cannot reach" | `python3 -m http.server 8765` not running, or manifest URL port differs | Start the server in `snippets/extension`; the manifest URL must be `http://localhost:8765/index.html` |
| Extension says no worksheet named "Category bar" | Sheet renamed or named with different case/spaces | Rename the sheet exactly `Category bar`, or change `SHEET` in `app.js` |
| Extension shows the column not found | Measure aggregated differently (AVG, or `Revenue` calc) | Put `SUM(Line Total)` on Columns, or set `REV` in `app.js` to the pill text shown |
| `webhook.py` refuses the URL | URL is `http://` | Tableau only delivers to HTTPS; use a tunnel or cloud function URL |

## Answer key

All code the lab asks you to type or edit, in order. Everything else is in `snippets/`.

**A2 configuration block (Tableau Public fallback):**

```javascript
const SERVER = "https://public.tableau.com";
const VIEW   = "https://public.tableau.com/views/MeridianExecutiveLab/Executive";
const TOKEN  = "";
```

**A2 configuration block (Tableau Cloud):**

```javascript
const SERVER = "https://10ax.online.tableau.com";
const VIEW   = "https://10ax.online.tableau.com/t/meridian/views/MeridianExecutiveAnalytics/Executive";
const TOKEN  = "<output of make_jwt.py>";
```

**A3 JWT claims (what `make_jwt.py` signs with HS256; header carries `kid` = secret ID and `iss` = client ID):**

```json
{"iss": "<client-id>", "sub": "catherine.king@meridianoutfitters.example", "aud": "tableau",
 "jti": "<uuid4>", "exp": "<now + 5 min, max 10>", "scp": ["tableau:views:embed", "tableau:metrics:embed"]}
```

**C GraphQL (both operations, as in `metadata_query.graphql`):**

```graphql
query DownstreamOfCertified {
  publishedDatasources(filter: {name: "Meridian Sales (Certified)"}) {
    id name isCertified projectName owner { username }
    downstreamWorkbooks { name projectName owner { username } sheets { name } dashboards { name } }
  }
}

query CalcsUsingLineTotal {
  columnFields(filter: {name: "Line Total"}) {
    name datasource { name __typename }
    referencedByCalculations { name formula datasource { name } }
  }
}
```

**D VDS request body:**

```json
{"datasource": {"datasourceLuid": "<luid from REST>"},
 "query": {"fields": [{"fieldCaption": "Region"},
                      {"fieldCaption": "Line Total", "function": "SUM", "fieldAlias": "Revenue", "sortDirection": "DESC"}]},
 "options": {"returnFormat": "OBJECTS", "debug": false}}
```

**E worksheet:** `Category` on Rows, `Line Total` (SUM) on Columns, sheet named `Category bar`; dashboard `Extension test` with an Extension object loaded from `manifest.trex`.

**F create request:**

```json
{"webhook": {"name": "meridian-certified-refresh-ok", "event": "DatasourceRefreshSucceeded",
 "webhook-destination": {"webhook-destination-http": {"method": "POST", "url": "https://hooks.meridianoutfitters.example/tableau/7f3a9c"}}}}
```

**Stretch 1:**

```python
opts = TSC.RequestOptions()
opts.filter.add(TSC.Filter(TSC.RequestOptions.Field.ProjectName, TSC.RequestOptions.Operator.Equals, "Prod"))
prod = list(TSC.Pager(server.workbooks, opts))
```

**Stretch 2:** add to `QUERY`:

```json
"filters": [{"field": {"fieldCaption": "Region"}, "filterType": "SET",
             "values": ["West", "Mountain", "Central", "East"], "exclude": false}]
```

**Stretch 3 (`app.js`, after `sum` is computed):**

```javascript
tableau.extensions.dashboardContent.dashboard
  .findParameterAsync("Selected Revenue").then((p) => p.changeValueAsync(sum));
```

Checkpoint values:

| Checkpoint | Expected (dry-run unless stated) |
|---|---|
| A1 | Page loads; amber status asks you to configure SERVER / VIEW / TOKEN |
| A2 | Dashboard loads; Region = West filters; a `markselectionchanged` line is logged; West all-years revenue $9,223,765.26 |
| A3 | Claims: `aud` = tableau, `sub` = catherine.king@…, `scp` includes tableau:views:embed, `exp` = +5 min |
| B | 3 workbooks in Prod; Executive has 5 views; 3 permission rules; Meridian Viewers Read=Allow |
| C | 3 workbooks / 16 sheets downstream; 7 calculations reference Line Total |
| D | Online 21,886,208.83 · West 9,223,765.26 · East 8,720,854.58 · Central 6,130,369.16 · Mountain 4,652,022.13; total 50,613,219.96 |
| E | Water Sports + Camping: 2 marks, 27,315,569.76; all seven: 7, 50,613,219.96; none: 0, 0.00 |
| F | `event` = DatasourceRefreshSucceeded; destination POST to an https:// URL; payload `resource` = DATASOURCE |
