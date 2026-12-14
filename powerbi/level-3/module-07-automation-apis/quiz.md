# Module 07 knowledge check: Automation, APIs and embedding

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** or **[DP-600]** are written in the style of that certification exam (PL-300 *Deploy and maintain assets*; DP-600 *Implement and manage an analytics solution*).

1. A script authenticates as a service principal and calls `GET https://api.powerbi.com/v1.0/myorg/groups`. What does the response list?
   - A. Microsoft 365 groups in the tenant
   - B. The workspaces the service principal is a member of
   - C. Every workspace in the tenant
   - D. The security groups the service principal belongs to

2. True or false: For a service principal to call the Power BI REST API, you must add the `Dataset.ReadWrite.All` and `Workspace.Read.All` API permissions to its app registration in Entra ID.

3. **[PL-300]** Sam has enabled the tenant setting *Service principals can use Fabric APIs* for the security group `PBI-Service-Principals` and added the app `Meridian-BI-Automation` to the workspace as Contributor. The nightly script's `POST .../datasets/{id}/refreshes` still returns 401. Which is the most likely cause?
   - A. Contributor cannot refresh; the app needs Admin
   - B. The app is not a member of `PBI-Service-Principals`, or the setting was changed less than 15 minutes ago
   - C. The script must use `notifyOption: MailOnFailure`
   - D. Refresh via API requires a user licence

4. Which statement about the response to `POST groups/{g}/reports/{r}/ExportTo` is correct?
   - A. It returns the PDF bytes in the response body
   - B. It returns `200 OK` with a download URL that is valid for 24 hours
   - C. It returns `202 Accepted` with an export id; the client polls `exports/{id}` until status is `Succeeded`, then downloads `exports/{id}/file`
   - D. It returns `201 Created` and emails the file to the caller

5. In refresh history (`GET .../refreshes?$top=1`), what does `"status": "Unknown"` mean?
   - A. The refresh failed for an unknown reason
   - B. The refresh is still in progress
   - C. The model has never been refreshed
   - D. The caller lacks permission to read the status

6. True or false: An enhanced refresh is started with the same `POST .../refreshes` URL as a plain refresh; adding a JSON body (for example `type`, `commitMode`, `objects`) is what makes it an enhanced refresh, and it requires the workspace to be on Fabric, Premium or PPU capacity.

7. **Scenario.** Marcus asks for the Meridian Executive report, filtered to the West region, as a PDF in his inbox every time the revenue data-driven alert fires. Describe the approach you would take and name the components. (2–3 sentences)

8. **[DP-600]** A software vendor embeds Power BI reports for 300 customer companies from a single Power BI tenant using one service principal. Customers must never be able to see each other's workspaces, and the vendor is hitting the limit on how many workspaces one identity can belong to. What should the vendor use?
   - A. Publish to web with a different link per customer
   - B. One Entra app registration per customer
   - C. Service principal profiles: one profile per customer, each added to that customer's workspace, with the `X-PowerBI-Profile-Id` header on API calls
   - D. Row-level security with a `Customer` table

9. Which embedding option is **public**, applies **no** row-level security, and is therefore normally disabled by tenant administrators?
   - A. Secure embed (File → Embed report → Website or portal)
   - B. Embed in SharePoint Online
   - C. Publish to web
   - D. Embed for your customers

10. In the JavaScript SDK (`powerbi-client`), which configuration value distinguishes an "app owns data" embed from a "user owns data" embed?
    - A. `type: 'report'` vs `type: 'dashboard'`
    - B. `tokenType: models.TokenType.Embed` vs `models.TokenType.Aad`
    - C. `permissions: Read` vs `permissions: All`
    - D. `embedUrl` containing `groupId` or not

11. **[PL-300]** A Power Automate flow runs *Refresh a dataset* and then, in the very next step, *Export To File for Power BI Reports*. The exported PDF shows yesterday's numbers. Why?
    - A. The Power BI connector cannot export reports
    - B. *Refresh a dataset* only starts the refresh and returns immediately; the flow must wait or poll refresh history before exporting
    - C. Export To File ignores the latest refresh unless `Bookmark` is set
    - D. The report must be re-published after every refresh

12. **Scenario.** During a code review you find a Python export script with `CLIENT_SECRET = "q7F~..."` at the top, committed to the team's Git repository, running as a service principal that is Admin of every Meridian workspace. List the three problems and what you would change. (2–4 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The REST API calls workspaces "groups"; without the `admin/` prefix, a caller sees only the workspaces it belongs to. Admin APIs (`admin/groups`) list the tenant. |
| 2 | False | Service principals ignore the fine-grained Power BI API permissions; they request the single `.../.default` scope and their rights come from the tenant setting plus workspace roles. Adding permissions is a common no-op. |
| 3 | B | Contributor can refresh; `NoNotification` is the only option a service principal may use; no licence is needed. The setting must cover the app (via the group) and takes up to 15 minutes to apply. |
| 4 | C | Export is asynchronous: `202` plus an id, poll the status (NotStarted → Running → Succeeded/Failed), then GET the file. |
| 5 | B | `Unknown` is the in-progress status; the others are Completed, Failed, Disabled (and Cancelled for enhanced refresh). |
| 6 | True | Same URL; the body turns it into enhanced refresh with per-partition control, retries and detailed status; it is a capacity feature. |
| 7 | — | Model answer: a Power Automate flow with the Power BI trigger *When a data driven alert is triggered* on the Total Revenue alert; actions *Refresh a dataset* (Meridian Enterprise Model), a wait or poll of refresh history, *Export To File for Power BI Reports* (Meridian Executive, PDF, report-level filter `Stores/Region eq 'West'`), and *Send an email (V2)* to Marcus with File Content attached as `Meridian-West.pdf`. The workspace must be on capacity for the export step; the same can be scripted with `export_report.py` if the trigger is a job rather than an alert. |
| 8 | C | Profiles are child identities of one service principal, isolated from each other, created with the Profiles API and selected per call with the `X-PowerBI-Profile-Id` header; they exist for exactly this multitenant case. RLS alone does not isolate workspaces; one app per customer does not scale; publish to web is public. |
| 9 | C | Publish to web creates an anonymous public URL and ignores RLS; secure embed, SharePoint and app-owns-data all authenticate the viewer or the app. |
| 10 | B | `TokenType.Embed` is for tokens from `GenerateToken` (app owns data); `TokenType.Aad` is the signed-in user's Entra token (user owns data). |
| 11 | B | The refresh action is fire-and-forget, exactly like the REST call; without a Delay or a Do-until poll of `refreshes?$top=1`, the export renders before the refresh finishes. |
| 12 | — | Model answer: (1) the secret is in source code and in Git history, so it is compromised: rotate it now, read it at run time from Azure Key Vault or an environment variable, and add a secret scanner; (2) the principal has Admin everywhere, violating least privilege: give the export job Viewer (or Contributor if it also refreshes) on only the workspaces it needs, and use separate principals per environment; (3) there is no audit or rotation plan: set a secret expiry policy (or move to a certificate) and review activity events for the app ID. |
