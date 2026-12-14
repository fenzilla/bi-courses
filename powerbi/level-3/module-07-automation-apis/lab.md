# Lab 7: Meridian automation scripts

**Course:** Power BI · Level 3 · Module 07
**Time:** 90 minutes (Part A ≈ 15 min, B ≈ 15, C ≈ 20, D ≈ 15, E ≈ 15, F ≈ 10). Every part has a **dry-run** path that needs no tenant, no app registration and no capacity.
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "I want the Meridian refresh, the West PDF for Marcus and the workspace inventory scripted and runnable from a job, not from someone's browser, and I want the report on the intranet without anyone emailing pbix files around." Marcus Oyelaran adds: "When the revenue alert fires, I want the West PDF in my inbox."
**You will build:** a PowerShell refresh script, a Python export and enhanced-refresh script, a Python embed-token generator, a Python admin-scan inventory script (all with dry-run modes), a Power Automate flow, and two embedding pages.
**Start from:** the **Meridian Analytics (Dev)** workspace as left by Lab 6: semantic model **Meridian Enterprise Model** and report **Meridian Executive** (both published in Module 05 Part H), paginated report **Meridian Store P&L** (Module 06), and the `Sales` partitions created by Module 3's incremental refresh policy (or see *Rejoining* below). No `.pbip` changes in this lab.
**Save as:** a folder `Meridian-L3-M07-scripts/` containing your copies of `snippets/` plus the outputs (`Meridian-West.pdf`, `inventory.json`, dry-run logs). Module 8 starts from the same workspace and reuses `inventory.json`.

## Before you start

- Software: **PowerShell 7** (or Windows PowerShell 5.1) with the `MicrosoftPowerBIMgmt` module (`Install-Module MicrosoftPowerBIMgmt -Scope CurrentUser`); **Python 3.10+**; for full mode `pip install msal requests`; a browser. Parts B, C and F run in dry-run mode with nothing but PowerShell and plain Python installed.
- Accounts, by part. **Dry-run only:** none. **Interactive (your own account):** a Power BI account that is a member of Meridian Analytics (Dev); enough for Part B live and Parts D and E step 1. **Service principal:** Part A completed with a Fabric administrator's help; needed for Parts C, E step 2 and F live. **Capacity:** Parts C (export to file, enhanced refresh) and E step 2 (embed tokens for production) need the workspace on a Fabric trial, Fabric, Premium or PPU capacity.
- Files needed: everything in `powerbi/level-3/module-07-automation-apis/snippets/`. Copy the folder to `Meridian-L3-M07-scripts/` and work there. The expected dry-run outputs are in `snippets/samples/`.
- Concepts from the lecture this lab exercises, in order: app registration and tenant settings ("Setting up a service principal for Meridian" through "Which setting unlocks which API"), PowerShell refresh and polling ("The Power BI REST API surface you will actually use", "PowerShell: list, find, refresh, poll", "Demo: refresh the Meridian model from PowerShell"), Python token and export ("Python: MSAL client credentials and requests", "Export to file: the async dance"), enhanced refresh ("Enhanced refresh: name the partitions, set the retries"), Power Automate ("Power Automate: alert → refresh → export → email"), embedding models and the JavaScript SDK ("Six ways to embed, from dangerous to powerful" through "Embed token lifecycle (app owns data)"), admin scan (the "Admin scan" row of the API surface table), limits and hygiene ("Throttling and limits that bite scripts", "Security hygiene checklist").

### Rejoining if you don't have the previous workspace

1. In the Fabric portal create a workspace **Meridian Analytics (Dev)** (on your trial capacity if you have one: **Workspace settings → License info → Trial**).
2. Open `Meridian-L3-M05.pbip` (Module 6 produced an `.rdl`, not a new project; any Level 3 `.pbip` will do) in Power BI Desktop and **Home → Publish** to that workspace.
3. In the workspace, the semantic model and the report are both named after the project. Rename them as Module 05 Part H did: open the semantic model's **Settings** (More options (...) → Settings) and set the name to **Meridian Enterprise Model**; for the report use **More options (...) → Settings** and the name **Meridian Executive**. If you would rather not rename, every script takes `--workspace`/`--report` or `-WorkspaceName`/`-DatasetName` parameters.
4. Confirm the report has a page with a **Total Revenue** card and that the model contains `Stores[Region]`. The paginated report is not needed in this lab.

---

## Part A: Register the app, or the "if you cannot" path (≈15 min)

Everything that runs without a person signed in needs an identity: an **Entra app registration** whose **service principal** is allowed to call Fabric APIs and is a member of the workspace. Steps 1–3 need only an ordinary account in most tenants; steps 4 and 5 need a **Fabric administrator** (step 4) and a workspace Admin (step 5).

1. Open the **Microsoft Entra admin center** (entra.microsoft.com) → **Identity → Applications → App registrations → New registration**. Name: `Meridian-BI-Automation`. Supported account types: **Accounts in this organizational directory only**. Leave Redirect URI empty. Click **Register**.
2. On the app's **Overview** page copy the **Application (client) ID** and the **Directory (tenant) ID** into a text file `config.env` (see step 7 for the format). These two GUIDs are not secrets.
3. **Certificates & secrets → Client secrets → New client secret**. Description `lab7`, expiry **90 days** (shortest offered is fine for a lab; Sam's policy at Meridian is 6 months). Click **Add** and copy the **Value** column immediately into your password manager or Azure Key Vault. It is shown once. Do **not** paste it into any script.
4. Do **not** add anything under **API permissions**. Service principals do not use the fine-grained Power BI permissions; access comes from the next two steps (the "Delegated vs application permissions" slide).
5. **Entra admin center → Groups → New group**: type **Security**, name `PBI-Service-Principals`, **Members → add** the `Meridian-BI-Automation` app. Click **Create**.
6. **Fabric administrator step.** Fabric portal → **Settings (gear) → Admin portal → Tenant settings → Developer settings → Service principals can use Fabric APIs** (older tenants show *Allow service principals to use Power BI APIs*) → **Enabled** → **Specific security groups** → `PBI-Service-Principals` → **Apply**. For Part F also enable **Admin API settings → Service principals can access read-only admin APIs** for the same group, and the two **Enhance admin APIs responses with ...** settings. Changes take up to 15 minutes to apply.
7. **Workspace step.** Open **Meridian Analytics (Dev) → Manage access → Add people or groups**, type `Meridian-BI-Automation`, role **Member**, **Add**. (Contributor is enough to refresh; Member lets the app read everything it needs for export and embed.)
8. Create `config.env` in your scripts folder with the two GUIDs only. Never commit a secret:

```bash
PBI_TENANT_ID=00000000-0000-0000-0000-000000000000
PBI_CLIENT_ID=00000000-0000-0000-0000-000000000000
# PBI_CLIENT_SECRET is set in the shell from Key Vault / your password manager, never stored here
```

> 📷 _Screenshot: the app's Overview page with Application (client) ID and Directory (tenant) ID visible, and the Manage access pane of the workspace listing Meridian-BI-Automation as Member._

**If you cannot** (no Entra rights, or your admin has not approved yet): do steps 1–3 if allowed, otherwise skip them; write `config.env` with the placeholder GUIDs `a1b2c3d4-0000-4000-8000-000000000007` for both values; and run every script in this lab in **dry-run** mode (`-WhatIf` in PowerShell, `--dry-run` in Python). Part B can also run **interactively** with your own account. Send your admin the Microsoft Learn page *Embed Power BI content with service principal and an application secret* (Resources slide) with the two setting names from step 6; that is the whole request.

> ✅ **Checkpoint A:** `config.env` contains two 36-character GUIDs and **no secret**. In full mode, **Manage access** lists `Meridian-BI-Automation` with role **Member**, and under **Tenant settings** the developer setting shows **Enabled for 1 security group**. In the "if you cannot" path, both GUIDs are the placeholder and you have written down the two tenant setting names to send to your admin.

## Part B: PowerShell: list, find, refresh, poll (≈15 min)

1. Open **PowerShell 7**. `cd` to your scripts folder. If scripts are blocked: `Set-ExecutionPolicy -Scope Process RemoteSigned`.
2. Open `list_and_refresh.ps1` in an editor and read the seven numbered sections. Note that it uses `[CmdletBinding(SupportsShouldProcess)]`, which is what gives it `-WhatIf`.
3. **Dry run first:** `.\list_and_refresh.ps1 -WhatIf`. Read the output: every request it would send is printed as `VERB https://api.powerbi.com/v1.0/myorg/...` with an `Authorization: Bearer <token>` line and a simulated response.
4. Count the requests: one `GET groups`, one `GET groups/{id}/datasets`, one `GET .../refreshes?$top=1` (the "is one already running?" check), one `POST .../refreshes` with the body below, and three polling `GET`s whose simulated status goes `Unknown`, `Unknown`, `Completed`.

```json
{"notifyOption":"NoNotification"}
```

5. **Interactive run (own account):** `.\list_and_refresh.ps1`. A browser opens; sign in. The workspace table now lists the real workspaces you belong to. The script finds **Meridian Analytics (Dev)** and **Meridian Enterprise Model**, posts the refresh (`202 Accepted`) and polls every 15 seconds.
6. **Service principal run (after Part A):**

```powershell
$env:PBI_CLIENT_SECRET = Read-Host -AsSecureString 'Client secret' | ConvertFrom-SecureString -AsPlainText
.\list_and_refresh.ps1 -ServicePrincipal -TenantId <tenant guid> -ClientId <client guid>
```

7. While it polls, open the semantic model in the portal → **More options (...) → Refresh history**. The newest row shows type **Via API** and status **In progress**, then **Completed**.
8. When the loop ends the script prints `Refresh Completed (ViaApi); started …; duration mm:ss`. Compare with the start and end time columns in refresh history.
9. Run the script a second time immediately after starting a refresh (live mode) to see the protective check fire: *A refresh is already running for this model* (or, if you remove the check, the service's own `400` response). One refresh at a time per model.

> 📷 _Screenshot: the PowerShell window with the polling lines ending in status=Completed, next to the portal's Refresh history showing the same Via API entry._

> ✅ **Checkpoint B:** Dry run: the output shows **3** workspaces (Dev, Test, Prod), **7** printed requests (1 + 1 + 1 + 1 POST + 3 polls), the last line reads `Refresh Completed (ViaApi); started 2026-11-19T07:30:00Z; duration 01:42`, and the string `Bearer <token>` appears but no real token ever does. Live: refresh history shows a **Via API** entry whose duration matches the script's printed duration to the second.

## Part C: Python: MSAL token, export the West PDF, enhanced refresh (≈20 min)

Export to file and enhanced refresh are **capacity features**. Dry-run works for everyone; live mode needs Part A and a workspace on a Fabric trial/Fabric/Premium/PPU capacity.

1. Open `export_report.py`. Find the three pieces from the lecture: `acquire_token_for_client` with the scope `https://analysis.windows.net/powerbi/api/.default` (the "Python: MSAL client credentials and requests" slide), the `ExportTo` body with a **report-level filter** ("Export to file: the async dance"), and `ENHANCED_REFRESH_BODY` ("Enhanced refresh: name the partitions, set the retries"). Notice `import msal` and `import requests` sit inside functions so a dry run needs neither.
2. **Dry run the export:** `python3 export_report.py --dry-run`. Read the printed `POST .../reports/{r}/ExportTo` and its body:

```json
{
  "format": "PDF",
  "powerBIReportConfiguration": {
    "reportLevelFilters": [ { "filter": "Stores/Region eq 'West'" } ]
  }
}
```

3. Follow the polling: three `GET .../exports/{id}` calls with `status=NotStarted`, `Running`, `Succeeded`, then `GET .../exports/{id}/file`, then `Dry run: would save 0 bytes to Meridian-West.pdf`. Compare your output with `samples/export_report.dry-run.txt`; they should be identical.
4. **Dry run the enhanced refresh:** `python3 export_report.py --dry-run --refresh-partitions`. The POST body names five `Sales` partitions (`2026Q1`, `2026Q2`, `2026Q3`, `2026Q410`, `2026Q411`: Power BI's Year / YearQn / YearQnMM scheme from Module 3, as they stand after a November 2026 refresh), `commitMode` `transactional`, `retryCount` 2, `maxParallelism` 2. The response is `202` with a `Location` header, and the script polls `GET .../refreshes/{refreshId}` until `Completed`, then prints per-partition status. Compare with `samples/export_report_refresh.dry-run.txt`.
5. Partition names depend on the date of the last refresh (a January 2027 refresh would show `2026` and `2027Q101` instead). If your Module 3 partitions are named differently (check in Tabular Editor 2: **File → Open → From DB**, expand Sales → Partitions), edit the `partition` values in `ENHANCED_REFRESH_BODY` (and in `enhanced_refresh_body.json`, the same body as a standalone file for Postman or `Invoke-PowerBIRestMethod -Body`).
6. **Live run:** set the three environment variables, then export:

```bash
export PBI_TENANT_ID=<tenant guid> PBI_CLIENT_ID=<client guid>
read -s PBI_CLIENT_SECRET && export PBI_CLIENT_SECRET      # typed, not stored
python3 export_report.py --region West --out Meridian-West.pdf
```

   (PowerShell: `$env:PBI_TENANT_ID = '...'` etc.) The export takes 20–90 seconds for the Meridian report; the script sleeps 5 seconds between polls.
7. Open `Meridian-West.pdf`. Every page is filtered to the West region: the **Total Revenue** card reads **$9,223,765.26** and the order count **19,901** (REFERENCE_NUMBERS, revenue by region). If the PDF shows the unfiltered $50,613,219.96, the filter column name is wrong for your model: it must be `Table/Column` exactly as in the model.
8. **Live enhanced refresh:** `python3 export_report.py --refresh-partitions`. In the portal's refresh history the entry's type is **Via Enhanced API**. If the service replies `400` naming a partition, fix the names (step 5).

> 📷 _Screenshot: the first page of Meridian-West.pdf with the Total Revenue card showing $9,223,765.26._

> ✅ **Checkpoint C:** Dry run: `diff` (or `fc` on Windows) between your output and `samples/export_report.dry-run.txt` is empty; the export log has **7** requests and the refresh log **6**. Live: `Meridian-West.pdf` exists, Total Revenue on it is **$9,223,765.26**, and refresh history shows one **Via Enhanced API** entry with status Completed.

## Part D: Power Automate: alert → refresh → export → email Marcus (≈15 min)

Needs a Power BI account (Pro or trial) and a Power Automate licence included with Microsoft 365. The export action, like the API, needs the workspace on capacity; without it, build the flow anyway and replace step 7 with a *Send an email* containing the report link.

1. **The alert.** In the workspace open the **Meridian Executive** dashboard. If there is none: open the **Meridian Executive** report, hover the **Total Revenue** card → **Pin visual** → **New dashboard** named `Meridian Executive` → **Pin**. On the dashboard tile → **More options (...) → Manage alerts → Add alert rule**: condition **Above**, threshold `50000000`, frequency **At most once an hour**, **Save and close**. Total Revenue is $50,613,219.96, so the alert fires after the next refresh.
2. Go to **make.powerautomate.com → My flows → New flow → Automated cloud flow**. Name `Meridian alert to West PDF`. Search the trigger **When a data driven alert is triggered** (Power BI connector). **Create**.
3. In the trigger, **Alert Id**: pick `Total Revenue` (the alert from step 1). Sign in to the Power BI connection if asked; the flow runs as this account from now on.
4. **+ New step → Power BI → Refresh a dataset**. Workspace **Meridian Analytics (Dev)**, Dataset **Meridian Enterprise Model**. This action starts the refresh and returns immediately (the "Power Automate: alert → refresh → export → email" slide).
5. **+ New step → Schedule → Delay**: Count `5`, Unit `Minute`. (Stretch 1 replaces this with a real poll.)
6. **+ New step → Power BI → Export To File for Power BI Reports**. Workspace **Meridian Analytics (Dev)**, Report **Meridian Executive**, Export Format **PDF**. Open **Show advanced options** and set the report-level filter field to `Stores/Region eq 'West'` (the field is labelled *Report Level Filters* or similar; it takes the same OData string as the API). Leave pages and bookmark empty.
7. **+ New step → Office 365 Outlook → Send an email (V2)**. To: Marcus's address (use your own in the lab). Subject: `Meridian West region: revenue alert`. Body: `The revenue alert fired. The refreshed West region report is attached.` **Show advanced options → Attachments Name**: `Meridian-West.pdf`; **Attachments Content**: pick **File Content** from the Export To File step's dynamic content.
8. **Save**. Then **Test → Manually**, and trigger the alert by refreshing the semantic model (Part B script, or **Refresh now** on the model). Alerts fire only when data changes or on the first evaluation after creation; if nothing happens within an hour, use **Run** on the trigger step's test pane, or temporarily lower the threshold and raise it again.
9. Open **Run history**. Each of the five steps shows a green check. Open the email: `Meridian-West.pdf` is attached and shows the West numbers.

> 📷 _Screenshot: the flow designer with five steps: When a data driven alert is triggered, Refresh a dataset, Delay, Export To File for Power BI Reports, Send an email (V2)._

> ✅ **Checkpoint D:** The flow has exactly **5** steps (1 trigger + 4 actions) and its latest run shows **5** green checks; the email has one attachment named `Meridian-West.pdf` whose Total Revenue card reads **$9,223,765.26**. Without capacity: 4 steps (no export) and an email with the report link; the run shows 4 checks.

## Part E: Embedding: secure embed, then app-owns-data with an embed token (≈15 min)

**Step 1: secure embed (Embed for your organisation, no code).**

1. In the portal open the **Meridian Executive** report → **File → Embed report → Website or portal**. A dialog shows a link and an `<iframe>` snippet whose `src` is `https://app.powerbi.com/reportEmbed?reportId=...&autoAuth=true&ctid=...`.
2. Copy the `<iframe>`. Open `embed.html` in an editor and replace the placeholder `<iframe ...>` with it (keep `class="frame"` and the `title` attribute if you like; the `src` is what matters).
3. Open `embed.html` in your browser (double-click). Sign in if prompted. The report renders inside the page; only people with access to the report can see it, and the Level 2 Module 10 RLS roles (**Region Manager**, **Store Manager**, **Executive**) apply. Try it from a browser profile where you are not signed in: you get a sign-in prompt, not data. That is the difference from **Publish to web**, which is public and ignores RLS (the "Six ways to embed, from dangerous to powerful" slide).

**Step 2: app owns data (Embed for your customers).**

4. Open `embed_token.py` and find the `GenerateToken` body builder (`build_body`): `reports`, `datasets`, `targetWorkspaces`, `lifetimeInMinutes`, and the optional `identities` block for RLS (the "Embed token lifecycle (app owns data)" slide).
5. **Dry run:** `python3 embed_token.py --dry-run --username catherine.king@meridianoutfitters.example --role "Region Manager" 2> request.log > embed-config.json`. The request (on stderr, now in `request.log`) is `POST https://api.powerbi.com/v1.0/myorg/GenerateToken` with the body below; stdout is the JSON the browser needs and nothing else (no service principal token).

```json
{
  "reports": [ { "id": "e9f0a1b2-0000-4000-8000-00000000000e", "allowEdit": false } ],
  "datasets": [ { "id": "d5e6f7a8-0000-4000-8000-00000000000d" } ],
  "targetWorkspaces": [ { "id": "a1b2c3d4-0000-4000-8000-000000000007" } ],
  "lifetimeInMinutes": 60,
  "identities": [ { "username": "catherine.king@meridianoutfitters.example",
                    "roles": ["Region Manager"],
                    "datasets": ["d5e6f7a8-0000-4000-8000-00000000000d"] } ]
}
```

6. Compare `request.log` with `samples/embed_token.dry-run.txt` and `embed-config.json` with `samples/embed-config.dry-run.json`. Open `embed-app-owns-data.html` in your browser **without changing it**. Because the token is the dry-run placeholder, the page does not call Power BI; the log box prints the exact configuration it would pass to `powerbi.embed()` (the "JavaScript SDK (powerbi-client): embed a report" slide): `type: "report"`, `tokenType: 1` (the SDK's `TokenType.Embed`), `embedUrl`, `id`, `permissions: 0` (Read) and `settings`.
7. **Live (Part A done, workspace on capacity):** get the real IDs (`Get-PowerBIReport -WorkspaceId` in PowerShell, or from the report URL), then `python3 embed_token.py --workspace-id ... --report-id ... --dataset-id ... --username <an email in security_region_access.csv> --role "Region Manager" > embed-config.json`. Paste the JSON over `EMBED_CONFIG` in `embed-app-owns-data.html`, open the page: the report renders filtered to that manager's region, and the log shows `loaded` then `rendered`. Without a capacity, the token is still issued (development mode) but embedding is limited; that is fine for the lab.
8. Read `scheduleTokenRefresh` in the HTML: two minutes before `expiration` it fetches a new token and calls `report.setAccessToken`. In a real app `fetchFreshToken` calls your backend, which runs the logic of `embed_token.py`; the browser never sees the service principal's secret or Entra token.

> 📷 _Screenshot: embed.html showing the Meridian Executive report inside the intranet-styled page after sign-in._

> ✅ **Checkpoint E:** `embed.html` shows the report after sign-in (or a sign-in prompt when signed out). The dry-run `request.log` matches `samples/embed_token.dry-run.txt`; `embed-config.json` has exactly **4** keys (`reportId`, `embedUrl`, `embedToken`, `expiration`); the app-owns-data page's log shows `"tokenType": 1` and `"permissions": 0`. Live: the embedded report for `catherine.king@…` shows Total Revenue **$9,223,765.26** (West).

## Part F: Admin scan inventory (≈10 min)

The scan API is the raw material for Module 8's governance audit. Live mode needs the **read-only admin APIs** tenant setting from Part A step 6.

1. Open `admin_scan.py`. The three calls: `POST admin/workspaces/getInfo?lineage=True&datasourceDetails=True&datasetSchema=True&datasetExpressions=True` with a body of up to 100 workspace IDs → `202` with a scan id; `GET admin/workspaces/scanStatus/{id}` until `Succeeded`; `GET admin/workspaces/scanResult/{id}`. Then `to_inventory` flattens the result.
2. **Dry run:** `python3 admin_scan.py --dry-run --out inventory.json`. The three requests print; `samples/scan_result_sample.json` stands in for the scan result; `inventory.json` is written.
3. Open `inventory.json`. Per workspace: `users` with roles (note the `App` principal `Meridian-BI-Automation` as Member), `semanticModels` with owner, endorsement, sensitivity label flag, table and measure counts, `measuresWithoutDescription`, refresh schedule and data sources (an ODBC source `dsn=meridian` behind a gateway), `reports` with type (`PowerBIReport` and `PaginatedReport`), `dashboards`. The `summary` block lists uncertified models and service principals with access.
4. `diff inventory.json samples/inventory_expected.json` (Windows: `fc`). No differences.
5. **Live:** get the workspace ID (`(Get-PowerBIWorkspace -Name 'Meridian Analytics (Dev)').Id`), set the three environment variables, then `python3 admin_scan.py --workspace-id <guid> --out inventory.json`. The scan takes a few seconds. If the result lacks `tables` or `measures`, your admin has not enabled the two *Enhance admin APIs responses* settings; the script still writes the inventory with counts of 0.
6. Keep `inventory.json` in your scripts folder; Lab 8 opens it.

> ✅ **Checkpoint F:** Dry run: the console ends with `Wrote inventory.json: 1 workspace(s), 1 semantic model(s), 2 report(s); uncertified models: none`; `inventory.json` lists **3** users, **4** tables, **3** measures and **2** measures without a description (`Total Cost`, `Margin %`); the file is byte-identical to `samples/inventory_expected.json`. Live: one workspace, the semantic model `Meridian Enterprise Model`, and at least the `Meridian Executive` report.

## Wrap-up

- Save everything in `Meridian-L3-M07-scripts/`: the five scripts, two HTML pages, `enhanced_refresh_body.json`, `config.env` (no secret), your dry-run logs, `inventory.json` and, if live, `Meridian-West.pdf`.
- What you built: an identity for automation (or the request to get one); refresh, export, embed-token and inventory scripts that all print their requests before they send them; a no-code flow that reacts to a Power BI alert; a secure intranet embed and an app-owns-data page with token renewal.
- What's next: Module 8 (Governance and adoption) runs the admin scan and activity events across a tenant, reads `inventory.json` from `Meridian-L3-M07-scripts/`, and turns the findings into Meridian's BI standards. The model project is still `Meridian-L3-M05.pbip`; Module 8 adds two descriptions to it.

## Stretch goals

1. **Replace the Delay in the Part D flow with a real poll.** After *Refresh a dataset*, add a **Do until** loop: inside it, **Power BI → Invoke an HTTP request** (or the HTTP action if your licence includes it) with method `GET` and URL `https://api.powerbi.com/v1.0/myorg/groups/{workspaceId}/datasets/{datasetId}/refreshes?$top=1`, then a 30-second **Delay**; loop condition: `body('Invoke_an_HTTP_request')?['value'][0]?['status']` is not equal to `Unknown`. Set the loop limit to 60 iterations. — *Answer:* the flow now proceeds to the export within one poll interval of the refresh finishing instead of a fixed five minutes; refresh history shows the export's render time just after the refresh's end time. `Unknown` is the in-progress status; `Completed` or `Failed` ends the loop, and a *Condition* on `Failed` should skip the export and email Sam instead.
2. **Nightly refresh from GitHub Actions.** Copy `snippets/github-action-nightly-refresh.yml` to `.github/workflows/nightly-refresh.yml` in a repository containing `snippets/list_and_refresh.ps1`. Add repository secrets `PBI_TENANT_ID`, `PBI_CLIENT_ID`, `PBI_CLIENT_SECRET`. Run it with **Run workflow** and `dry_run` ticked first. — *Answer:* the dry-run job log shows the same seven requests as Checkpoint B and the `What if:` line from `ShouldProcess`; untick `dry_run` and the live job ends with `Refresh Completed (ViaApi)`. The cron `30 10 * * *` is 02:30 Pacific (standard time); GitHub cron is always UTC. If the refresh fails, the script exits 1, the job fails, and GitHub emails the repository owner: free failure alerting.
3. **The same calls with the fab CLI.** `pip install ms-fabric-cli`, then:

```bash
fab auth login                                            # interactive; -A spn + env vars for a service principal
fab ls                                                    # workspaces, listed as "Name.Workspace"
fab ls "Meridian Analytics (Dev).Workspace"               # items: ...SemanticModel, ...Report
fab get "Meridian Analytics (Dev).Workspace/Meridian Enterprise Model.SemanticModel" -q id
fab api -X get  workspaces                                # raw Fabric REST call, token handled for you
fab api -X post "workspaces/<ws id>/semanticModels/<model id>/refreshes"
```

   — *Answer:* `fab ls` shows the three Meridian workspaces; the `-q id` query prints the semantic model's GUID, the same GUID `Get-PowerBIDataset` returned in Part B; the final `fab api` call returns `202` and a refresh appears in refresh history. The Fabric CLI and the semantic-model refresh endpoint of the Fabric REST API are still evolving (some verbs are preview): if a command is rejected, run `fab --help` and `fab api --help` and check the Fabric REST API reference for the current path.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `Install-Module` fails or `Import-Module MicrosoftPowerBIMgmt` says not found | Execution policy, or module installed for another PowerShell edition | `Set-ExecutionPolicy -Scope Process RemoteSigned`; install with `-Scope CurrentUser` from the same PowerShell (5.1 vs 7) you run the script in |
| `401 Unauthorized` with `PowerBINotAuthorizedException` on every call, token issued fine | Service principal not covered by the *Service principals can use Fabric APIs* tenant setting, or not yet a workspace member; settings take up to 15 min | Part A steps 6–7; wait 15 minutes; check the app is in `PBI-Service-Principals` |
| `400` on `POST .../refreshes` | A refresh is already running (one at a time per model), or 8 refreshes/day used on a shared-capacity workspace | Wait for `Completed` in refresh history; move the workspace to trial capacity for unlimited API refreshes |
| Export: `400`/`404` or a PDF with unfiltered totals | Report-level filter column not `Table/Column` exactly as in the model, or the report is not in the named workspace | Use `Stores/Region eq 'West'`; check `--workspace` and `--report` names |
| Export or enhanced refresh: error mentions capacity / feature not available | Workspace on shared (Pro) capacity | **Workspace settings → License info → Trial** (or Fabric/Premium/PPU), then retry |
| `ModuleNotFoundError: No module named 'msal'` in live mode | Packages not installed (dry-run never needs them) | `pip install msal requests`; or run with `--dry-run` |
| Admin scan `401` while refresh works | *Service principals can access read-only admin APIs* not enabled for the group | Part A step 6, second setting |
| `embed.html` shows "This content isn't available" | Placeholder IDs still in the `src`, or no access to the report | Re-copy the iframe from **File → Embed report → Website or portal**; check workspace access |
| Flow run fails at *Export To File* with a licensing or capacity error | Same capacity requirement as the API | Move the workspace to capacity, or replace the step with an email containing the report link (Part D note) |

## Answer key

All request bodies used in this lab, in order:

```json
// Part B: plain refresh (POST groups/{g}/datasets/{d}/refreshes)
{"notifyOption":"NoNotification"}

// Part C: export to file (POST groups/{g}/reports/{r}/ExportTo)
{
  "format": "PDF",
  "powerBIReportConfiguration": {
    "reportLevelFilters": [ { "filter": "Stores/Region eq 'West'" } ]
  }
}

// Part C: enhanced refresh (POST groups/{g}/datasets/{d}/refreshes) — snippets/enhanced_refresh_body.json
{
  "type": "Full",
  "commitMode": "transactional",
  "maxParallelism": 2,
  "retryCount": 2,
  "objects": [
    { "table": "Sales", "partition": "2026Q1" },
    { "table": "Sales", "partition": "2026Q2" },
    { "table": "Sales", "partition": "2026Q3" },
    { "table": "Sales", "partition": "2026Q410" },
    { "table": "Sales", "partition": "2026Q411" }
  ]
}

// Part E: embed token (POST GenerateToken)
{
  "reports": [ { "id": "<report id>", "allowEdit": false } ],
  "datasets": [ { "id": "<dataset id>" } ],
  "targetWorkspaces": [ { "id": "<workspace id>" } ],
  "lifetimeInMinutes": 60,
  "identities": [ { "username": "catherine.king@meridianoutfitters.example",
                    "roles": ["Region Manager"], "datasets": ["<dataset id>"] } ]
}

// Part F: admin scan (POST admin/workspaces/getInfo?lineage=True&datasourceDetails=True&datasetSchema=True&datasetExpressions=True)
{ "workspaces": [ "<workspace id>" ] }
```

Token request (Python, Parts C, E, F):

```python
app = msal.ConfidentialClientApplication(CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}",
        client_credential=CLIENT_SECRET)
token = app.acquire_token_for_client(
        scopes=["https://analysis.windows.net/powerbi/api/.default"])["access_token"]
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | `config.env` holds 2 GUIDs, no secret; app is workspace **Member**; tenant setting **Enabled for 1 security group** |
| B | Dry run: 3 workspaces, 7 requests, `Refresh Completed (ViaApi) … duration 01:42`; live: Via API entry, duration matches |
| C | Dry run identical to `samples/export_report.dry-run.txt` (7 requests) and `samples/export_report_refresh.dry-run.txt` (6 requests); live: `Meridian-West.pdf` Total Revenue **$9,223,765.26**, orders **19,901** |
| D | 5 flow steps, 5 green checks, attachment `Meridian-West.pdf` showing **$9,223,765.26** |
| E | `request.log` = `samples/embed_token.dry-run.txt`; `embed-config.json` has 4 keys; page log shows `"tokenType": 1`, `"permissions": 0`; live West total **$9,223,765.26** |
| F | `inventory.json` = `samples/inventory_expected.json`: 1 workspace, 1 model, 2 reports, 3 users, 4 tables, 3 measures, 2 without description |
