# Lab 11: Publish, dashboard, app, refresh

**Course:** Power BI · Level 1 · Module 11
**Time:** 60–75 minutes
**Stakeholder request:** Dana Whitfield, CEO, asks: "I want the Meridian numbers on one screen on my phone, and an email the moment total revenue passes $50 million." Sam Kowalczyk, IT / Data Platform lead, adds: "Publish to a Dev workspace, not My workspace, and tell me how refresh is going to work."
**You will build:** a published report and semantic model in a `Meridian Analytics (Dev)` workspace, a `Meridian Executive` dashboard with a data alert, a working (or documented) refresh plan, and an app for an Executives audience.
**Start from:** `Meridian-L1-M10.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L1-M11.pbix` plus the published items in the Service

> ⚠️ **This lab requires a Power BI account**: a Microsoft Fabric trial or a Power BI Pro licence, signed in to Power BI Desktop. A Free licence lets you publish only to My workspace. If you cannot get an account, read Parts A–F so you know the steps, then complete the **Offline alternative** at the end of this lab (export to PDF and write the publishing plan). It is a full, gradable deliverable.

## Before you start

- Files needed: `Meridian-L1-M10.pbix`; `shared-data/data/L1-core/` (the CSV folder your model reads); optionally a OneDrive for Business or SharePoint Online site you can write to.
- Account: open a browser at the Power BI Service (`app.powerbi.com`), sign in, click your initials top-right (the account manager) and, if offered, **Start trial**. Wait for the confirmation before Part A.
- Concepts from the lecture this lab exercises, in order: the Service and workspaces (the "Desktop builds, the Service shares", "Touring the Fabric portal", "My workspace vs shared workspaces" and "Workspace roles" slides), publishing and the semantic model / report split (the "Publishing from Power BI Desktop", "What publishing creates" and "Semantic model vs report" slides), dashboards, pinning, apps, sharing (the "Dashboards vs reports", "Pinning tiles and live pages", "Apps", "Sharing options" and "Licensing for consumers" slides), refresh and gateways (the "Scheduled refresh", "Why file sources need a gateway", "Personal mode vs standard mode" and "The gateway-free alternative" slides), endorsement and labels (the "Sensitivity labels and endorsement" and "Bringing the numbers to people" slides).

### Rejoining if you don't have the previous file

Open `Meridian-L1-M08.pbix` or later if you have it. If you have nothing, load `sales_all.csv`, `products.csv`, `stores.csv`, `customers.csv` and `dates.csv` from `L1-core`, create the four relationships (Sales → Products on ProductID, Stores on StoreID, Customers on CustomerID, Dates on OrderDate → Date), create the measures below in a `_Measures` table, and build one page named **Overview** with four cards (Total Revenue, Gross Margin, Order Count, Average Order Value) and a line chart of Total Revenue by Dates[YearMonth]. That is enough for every part of this lab.

```dax
Total Revenue = SUM ( Sales[LineTotal] )
```
```dax
Total Cost = SUM ( Sales[LineCost] )
```
```dax
Gross Margin = [Total Revenue] - [Total Cost]
```
```dax
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
```
```dax
Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )
```

---

## Part A: Sign in, create a workspace, publish (≈15 min)

1. Open `Meridian-L1-M10.pbix` in Power BI Desktop. Immediately **File → Save as** `Meridian-L1-M11.pbix` so you never overwrite Module 10's file.
2. In the top-right corner of Desktop, click **Sign in** and use the account you started the trial with. Your name should appear where the Sign in link was.
3. Switch to the browser. In the Service, click **Workspaces** in the left navigation pane, then **+ New workspace** (at the bottom of the workspace list).
4. Name it exactly `Meridian Analytics (Dev)`. Leave the description blank. If an **Advanced** section offers a licence mode, choose **Trial** (or **Pro** if you have Pro and no trial). Click **Apply**.
5. The new, empty workspace opens. Note the buttons across the top: **+ New item**, **Manage access**, **Settings** (the gear or the **...** menu).

> 📷 _Screenshot: the empty Meridian Analytics (Dev) workspace with the Manage access button visible._

6. Back in Desktop: **Home → Publish** (the Share group, right end of the Home ribbon). If prompted, click **Save**.
7. In the **Publish to Power BI** dialog, select **Meridian Analytics (Dev)** and click **Select**. Wait for "Success!".
8. Click the link **Open 'Meridian-L1-M11.pbix' in Power BI**. The report opens in the Service in reading view.
9. Test it: pick a year in the Year slicer, right-click a store on the map and drill through to Store detail, click your navigation buttons and the **Reset** button (the Reset view bookmark from Module 9). In the Service a plain click works; no Ctrl needed. Everything from Modules 9 and 10 should work in the browser.
10. Click **Meridian Analytics (Dev)** in the breadcrumb at the top to return to the workspace. You should see **two** items named `Meridian-L1-M11`: one with the **report** icon and one with the **semantic model** icon. Hover over each to see its type.
11. Rename both using the **More options (...)** menu that appears when you hover over a row → **Settings** (semantic model) or **Rename** (report): semantic model → `Meridian Sales`; report → `Meridian Sales Overview`.
12. Open the semantic model's **More options (...) → View lineage** (or the workspace's **Lineage view** toggle, top-right). Note the arrow from the semantic model to the report. Close it.

> ✅ **Checkpoint A:** The workspace lists exactly two items, `Meridian Sales` (semantic model) and `Meridian Sales Overview` (report). Opening the report and clearing all filters, the Total Revenue card reads **$50,613,219.96**, the same number as in Desktop, because the Service holds the data you imported when you saved.

## Part B: Build the Meridian Executive dashboard (≈15 min)

1. Open the report `Meridian Sales Overview` and go to the **Overview** page in reading view.
2. Hover over the **Total Revenue** card. In the visual's top-right corner, click the **pin icon** (tooltip "Pin visual").
3. In the **Pin to dashboard** dialog, choose **New dashboard**, type `Meridian Executive`, and click **Pin**. A confirmation appears with a **Go to dashboard** link; do not click it yet.
4. Repeat steps 2–3 for the other three KPI cards on the Module 10 Overview, **Margin %**, **Order Count** and **Online Share**, this time choosing **Existing dashboard → Meridian Executive**. (If you rejoined, pin whichever four cards your Overview has.)
5. Pin the **revenue trend** line chart (Total Revenue by month) the same way. That is five tiles.
6. Now pin the whole page as a live tile: in the report's top bar, open **More options (...)** and choose **Pin to a dashboard** (the page-level pin; it may be described as "Pin to dashboard" with a live page note). Choose **Existing dashboard → Meridian Executive** and **Pin live**.
7. In the navigation pane, open **Workspaces → Meridian Analytics (Dev)** and click the dashboard **Meridian Executive** (dashboard icon).
8. Click **Edit** (top bar) if tiles are not already draggable. Drag the four KPI tiles into one row across the top. Resize the trend chart tile (drag its bottom-right corner) to span the width under them. Put the live page tile at the bottom.
9. Hover over the Total Revenue tile → **More options (...) → Edit details**. Set **Title** to `Total Revenue (all years)` and tick **Display last refresh time**. Apply.
10. Set the alert: hover over the Total Revenue tile → **More options (...) → Manage alerts** (bell icon). Click **+ Add alert rule**.
11. Configure: Title `Revenue over 50M`; Condition **Above**; Threshold `50000000`; Maximum notification frequency **At most once an hour**; tick **Send me email too**. **Save and close**.
12. Click on the live page tile and use the year slicer inside it to confirm it stays interactive; then click one of the card tiles and note that it opens the underlying report instead.

> 📷 _Screenshot: the Meridian Executive dashboard with four KPI tiles in a row, the revenue trend beneath, and the live Overview page at the bottom; the Total Revenue tile shows the bell icon._

> ✅ **Checkpoint B:** The dashboard has **6 tiles** (4 cards, 1 chart, 1 live page). The Total Revenue tile reads **$50,613,219.96**. Because that is above the $50,000,000 threshold, the alert fires at the next data refresh or alert evaluation (you may receive the email within an hour or after Part C's successful refresh; alerts are evaluated against refreshed data, so without a successful refresh you may not see it in class, which is expected).

## Part C: Refresh, credentials and the gateway requirement (≈15 min)

1. In the workspace, hover over the semantic model **Meridian Sales** → **More options (...) → Settings**.
2. Expand **Data source credentials**. Your folder source (the `DataFolder` path, something like `C:\...\L1-core`) shows a **warning icon** and a message that the data source cannot be refreshed because credentials are invalid or a gateway is required.
3. Click **Edit credentials** next to it. Observe: the only authentication method offered for a file path is Windows/Anonymous, and the Service cannot reach your local drive regardless. Cancel.
4. Expand **Gateway and cloud connections**. Observe that no gateway is listed (or it reads **Not configured / Offline**) and the data source is listed as needing one.
5. Expand **Refresh**. Note the **Configure a refresh schedule** toggle is disabled until credentials are valid, and the note about how many time slots are allowed (8 per day on a Pro/shared workspace; 48 on a capacity or trial capacity workspace).
6. Close Settings. On the semantic model row, click the **Refresh now** icon (circular arrow). Wait ~30 seconds, then **More options (...) → Refresh history**. Read the error: it names your data source path and says a gateway is required. This is expected.

> ✅ **Checkpoint C1:** Refresh history shows **one failed on-demand refresh** whose message mentions the data source path and the on-premises data gateway.

**Write down (in your lab notes) the two fixes:**

- **Fix 1, gateway (personal mode):** download the *On-premises data gateway (personal mode)* from the Service (account manager → Download → Data gateway, or the gateway download page on Microsoft Learn), install it on the same PC that holds the `L1-core` folder, sign in with your Power BI account. Return to **Settings → Gateway and cloud connections**, switch on **Use an On-premises or VNet data gateway**, and map the data source to the gateway. Refresh succeeds while this PC is on. Only you can use this gateway; it supports Import only. Many organisations block installing it; if yours does, use Fix 2.
- **Fix 2, OneDrive/SharePoint (no gateway):** copy `L1-core` to a OneDrive for Business or SharePoint Online document library and re-point the model's source to the SharePoint folder connector, using the `DataFolder` parameter from Module 4 to hold the site URL. The Service then refreshes cloud-to-cloud with your Microsoft 365 sign-in.

**Students with OneDrive for Business or SharePoint access: do Fix 2 now.**

7. In File Explorer, copy the whole `L1-core` folder into a OneDrive for Business folder (e.g. `OneDrive - Meridian\PowerBI\L1-core`) or upload it to a SharePoint document library. Wait for sync to finish.
8. Find the **site URL**. For SharePoint: the part of the address up to and including `/sites/<name>`, e.g. `https://contoso.sharepoint.com/sites/Meridian`. For OneDrive for Business: open OneDrive in the browser and copy the address up to `/personal/<your_name>_contoso_onmicrosoft_com` (that is a SharePoint personal site; use `https://contoso-my.sharepoint.com/personal/<...>`).
9. In Desktop: **Home → Transform data**. In the Queries pane select the parameter **DataFolder** and change its **Current Value** to the site URL from step 8.
10. Select your **Sales** query (the one built with the Folder connector in Module 2). Click the **Source** step. Since Module 4 it reads `Folder.Files(DataFolder & "\sales_monthly")`. Replace the step with the SharePoint folder connector, keeping the parameter (the folder filter comes in the next step):

```m
Source = SharePoint.Files(DataFolder, [ApiVersion = 15])
```

11. Insert a filter step after Source so only your sales files are included: click the filter arrow on **Folder Path** → **Text Filters → Contains** → type `L1-core/sales_monthly`. The later **Combine files** steps from Module 2 (Filtered Hidden Files, Invoke Custom Function, Expanded Table Column) continue to work unchanged because they see the same `Content` column.
12. When prompted for credentials for the SharePoint site, choose **Microsoft account** (also labelled Organizational account) and sign in.
13. Repeat the pattern for every remaining file query. In your Module 10 file these are **Products** (`\messy\products_export_raw.csv`, Module 3), **Stores** (`\stores.csv`; its Source still holds the literal Module 2 path, so replace the whole string), the three staging queries **Customers_West**, **Customers_Central** and **Customers_East** (`\customers_regional\...`, Module 4; `Customers` itself is an append and needs nothing) and **StoreBudget2026** (`\messy\store_budget_2026_wide.csv`, Module 3). `Dates` has been a DAX table since Module 6 and needs nothing. First **delete** the load-disabled leftovers `Products_Original` (Module 3) and `Dates_csv` (Module 6): the Service still lists their local paths as data sources even though they never load. Change each Source step from `Csv.Document(File.Contents(DataFolder & "\messy\products_export_raw.csv"), ...)` to the Web connector on the file URL:

```m
Source = Csv.Document(
    Web.Contents(DataFolder & "/Shared%20Documents/L1-core/messy/products_export_raw.csv"),
    [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
)
```

   Adjust `/Shared%20Documents/` to your library's folder path (for a OneDrive personal site it is `/Documents/`) and the file part for each query. Confirm **Products** still shows 343 rows, **Customers** 24,000, **Sales** 169,502.
14. **Home → Close & Apply**. Save, then **Home → Publish** to `Meridian Analytics (Dev)` and confirm **Replace**.
15. In the Service, open **Meridian Sales → Settings → Data source credentials**. Click **Edit credentials** on the SharePoint source, choose **OAuth2**, sign in. The warning disappears.
16. Expand **Refresh**, switch the schedule **On**, set **Daily**, time zone to yours, add one time slot at **06:00**, tick **Send refresh failure notifications to the semantic model owner**. **Apply**.
17. Click **Refresh now** and check **Refresh history**.

> ✅ **Checkpoint C2 (Fix 2 students):** Refresh history shows a **Completed** on-demand refresh, and the report's Total Revenue card still reads **$50,613,219.96** (same files, same numbers). The alert from Part B now fires on this refresh.

> ✅ **Checkpoint C3 (everyone):** Your lab notes contain the error message, both fixes in one or two sentences each, and which one Sam should use in production (standard-mode gateway or SharePoint-hosted files, not personal mode).

## Part D: Create and publish an app (≈10 min)

1. In the workspace **Meridian Analytics (Dev)**, click **Create app** (top bar).
2. **Setup** tab: App name `Meridian Analytics`; description `Executive view of Meridian Outfitters sales. Dev version.`; choose a theme colour. Click **Next** (or the **Content** tab).
3. **Content** tab: click **+ Add content** and tick **Meridian Executive** (dashboard) and **Meridian Sales Overview** (report). Drag the dashboard above the report so it opens first. Click **Next**.
4. **Audience** tab: rename the default audience to `Executives`. In the **Manage audience access** panel on the right, add yourself and (if available) a classmate or the instructor. Leave both items visible for this audience. Note the option **Allow users to share the semantic models in the app audience**; leave it off.
5. Click **Publish app**. Confirm. Copy the **app link** from the success dialog.
6. Open the app link in a new tab (or **Apps** in the navigation pane → **Meridian Analytics**). Notice the clean left menu with only the two items and no sign of the workspace or semantic model.
7. Back in the workspace, change the dashboard (e.g. move a tile). Open the app again: it has **not** changed. Return to the workspace → **Update app** → **Update app** again to push the change. Reload the app to confirm.

> 📷 _Screenshot: the Meridian Analytics app opened on its dashboard, with the two-item navigation on the left._

> ✅ **Checkpoint D:** The app lists exactly **2 items** for the Executives audience, opens on the dashboard, and your edit appears only after **Update app**.

## Part E: Share, subscribe, mobile (≈10 min)

1. Open the report **Meridian Sales Overview**. Click **Share** (top bar).
2. In the link settings, choose **Specific people** and type a classmate's email (if you have no classmate, choose **People in your organization** and simply read the options). Untick **Allow recipients to share this report** and leave **Allow recipients to build content with the data associated with this report** ticked so they could use Analyze in Excel. Click **Send** or **Copy link**.
3. In the same dialog, open **Manage permissions** (or **More options**) and look at the **Direct access** list: you see yourself as owner and the people you just shared with. Close.
4. Subscribe yourself: **Subscribe to report** (envelope icon in the top bar) → **+ Add new subscription** (or **Create a subscription**). Name it `Meridian daily`; recipients: you; frequency **Daily**, time **07:00**; attachment **PDF**; start date today. **Save and close**. You will receive the first email at the next scheduled time.
5. If you have the Power BI Mobile app on your phone: sign in, open **Apps → Meridian Analytics**, open the dashboard, then open the report and confirm the **mobile layout** you built in Module 10 appears when the phone is held upright. If you have no phone available, write one sentence describing what the mobile layout would show.
6. Optional: **File → Export → PDF** from the Service to see the export, and **File → Export → Analyze in Excel** to see the live pivot workbook (requires Excel).

> ✅ **Checkpoint E:** Manage permissions shows at least **one direct-access entry other than you** (or the link-type you chose if you had nobody to share with), and the subscription list shows **Meridian daily**.

## Part F: Endorsement and sensitivity label (≈5 min)

1. In the workspace, **Meridian Sales** (semantic model) → **More options (...) → Settings** → expand **Endorsement and discovery**.
2. Select **Promoted**. (**Certified** is greyed out unless your admin has added you to the certifiers group; that is expected.) Tick **Make discoverable** if present. **Apply**.
3. Return to the workspace: the semantic model row now shows a **Promoted** badge. Open **OneLake catalog** in the navigation pane and find `Meridian Sales` near the top with its badge.
4. Sensitivity label (only if your tenant shows the option): open the report **Meridian Sales Overview**, and in the top bar find the **sensitivity label** indicator (a tag icon or text such as "Sensitivity: None"). Choose **Confidential** or the nearest internal label your organisation offers. If no label option appears, your tenant has not enabled Microsoft Purview Information Protection for Power BI; write that down and move on.

> ✅ **Checkpoint F:** The semantic model shows the **Promoted** badge in the workspace list and in OneLake catalog.

## Wrap-up

- Save `Meridian-L1-M11.pbix` in Desktop (if you did Fix 2, this file now points at SharePoint; if not, it is identical to Module 10's file plus the save).
- What you built: a Dev workspace with a renamed semantic model and report; the `Meridian Executive` dashboard with six tiles and a $50M alert; a refresh schedule, or a documented explanation of why it fails and the two fixes; the `Meridian Analytics` app for an Executives audience; a share, a subscription and a Promoted endorsement.
- What's next: Module 12 (capstone) opens `Meridian-L1-M11.pbix` (17 measures: the 12 from Module 7 plus `Selected Store`, `Online Revenue`, `Online Share`, `Overview Title` and `Channel Title` from Modules 9–10), builds the four-page `Meridian-L1-Capstone.pbix`, and publishes it into this same workspace.

## Offline alternative (students without a Power BI account)

Do this instead of Parts A–F. It takes 45–60 minutes and is graded on the same objectives.

1. Open `Meridian-L1-M10.pbix`, **File → Save as** `Meridian-L1-M11.pbix`.
2. In Desktop, **File → Export → Export to PDF**. Save as `Meridian-L1-M11.pdf`. Open it and confirm every report page is present (Export to PDF skips hidden pages, so your tooltip and drill-through pages, if hidden, will not appear; note that).
3. Create a document `Meridian-L1-M11-publishing-plan.md` (or .docx) with these sections, each 2–6 sentences or a short table:
   1. **Workspace:** name (`Meridian Analytics (Dev)`), why not My workspace, who gets which role (Sam Admin; you Contributor; Dana, Marcus, Lena Viewer; justify each in one clause).
   2. **What publishing creates:** the two items, what each holds, which one gets refresh and which one gets shared, and how Priya could build her own report on the semantic model.
   3. **Dashboard design:** the six tiles of `Meridian Executive` (four KPI cards, revenue trend, live Overview page), their arrangement, and the alert rule (tile, condition, threshold `50,000,000`, frequency, email). State the current Total Revenue ($50,613,219.96) and whether the alert fires.
   4. **Refresh and gateway:** why a refresh of `C:\...\L1-core` fails from the Service; the personal-mode gateway fix and its limits; the OneDrive/SharePoint fix including which Power Query steps change (Folder.Files → SharePoint.Files; File.Contents → Web.Contents; the `DataFolder` parameter holding the site URL); your recommendation for Sam's production setup; the schedule (daily 06:00, 8/day limit on Pro vs 48 on capacity).
   5. **Distribution:** the app (`Meridian Analytics`, audience `Executives`, items, update process) versus a share link; the licensing rule for Dana, Marcus and Lena (Pro each, unless Meridian buys F64+ capacity); why publish to web is forbidden for this data.
   6. **Governance:** Promoted vs Certified for the semantic model and who may certify; which sensitivity label the report should carry and what it requires; a daily subscription for Dana (time, format).
4. Deliver `Meridian-L1-M11.pbix`, `Meridian-L1-M11.pdf` and the publishing plan.

> ✅ **Offline checkpoint:** The PDF has one page per visible report page, and the plan names the correct role for each of the four Meridian people, the correct alert threshold, and both refresh fixes.

## Stretch goals

1. **Thin report.** In a new Desktop file, **Home → Get data → Power BI semantic models**, pick `Meridian Sales`, and build a one-page report with a bar chart of Total Revenue by Region. Publish it to the Dev workspace. — *Answer:* The workspace now shows a second report but still one semantic model; the Lineage view shows both reports hanging off `Meridian Sales`. Online = $21,886,208.83, West = $9,223,765.26.
2. **Second audience.** Add an audience `Store Managers` to the app that sees only the report (not the dashboard) and add a classmate to it. — *Answer:* Audience tab → **+ New audience**; untick the dashboard under that audience; **Update app**. The classmate's app shows one item.
3. **Workspace role test.** Give a classmate the **Viewer** role on the workspace (Manage access → Add people or groups) and have them try to edit the report. — *Answer:* They can open and interact but the **Edit** option is absent; they also cannot see **Manage access**. Remove the role afterwards.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Publish dialog shows only **My workspace** | Account has no Pro, PPU or trial licence, or the trial has not finished activating | Start the Fabric trial from the account manager (top-right initials); wait a few minutes; sign out and back in to Desktop |
| **+ New workspace** is missing or greyed out | Tenant admin restricts workspace creation to a group | Ask the instructor for a pre-created workspace, or publish to My workspace and read along for the workspace steps |
| No **pin icon** appears on hover | You are in **Editing** view, or the visual is a slicer/button (cannot be pinned individually) | Switch to **Reading view**; pin a card or chart instead |
| **Manage alerts** is missing on a tile | Alerts work only on **card, KPI and gauge** tiles pinned from a report (not on live page tiles or charts) | Set the alert on the Total Revenue card tile, not the line chart or live page |
| Data source credentials show a warning and **Refresh** schedule is disabled | Source is a local file path; the Service cannot reach it | Expected. Apply Fix 1 (personal gateway) or Fix 2 (OneDrive/SharePoint) in Part C |
| SharePoint.Files returns an "access to the resource is forbidden" error | Wrong site URL (you used the full folder path instead of the site root) or wrong auth method | Use only the site root (`.../sites/<name>`) in `DataFolder` and filter on **Folder Path**; sign in with Microsoft/Organizational account |
| App link opens "You need permission" for a classmate | They are not in the audience, or they lack a Pro/trial licence and the workspace is not on F64+/Premium capacity | Add them to the **Executives** audience and **Update app**; confirm their licence |

## Answer key

All formulas used in this lab, in order (Rejoining measures and Part C, Fix 2 M steps):

```dax
Total Revenue = SUM ( Sales[LineTotal] )
Total Cost = SUM ( Sales[LineCost] )
Gross Margin = [Total Revenue] - [Total Cost]
Order Count = DISTINCTCOUNT ( Sales[OrderID] )
Average Order Value = DIVIDE ( [Total Revenue], [Order Count] )
```

```m
// Sales query, Source step (replaces Folder.Files(DataFolder & "\sales_monthly") from Module 4)
Source = SharePoint.Files(DataFolder, [ApiVersion = 15])
// then: Table.SelectRows(Source, each Text.Contains([Folder Path], "L1-core/sales_monthly"))

// Single-file queries (Products, Stores, Customers_West/Central/East, StoreBudget2026), Source step
// (replaces Csv.Document(File.Contents(DataFolder & "\messy\products_export_raw.csv"), ...) and the like)
Source = Csv.Document(
    Web.Contents(DataFolder & "/Shared%20Documents/L1-core/messy/products_export_raw.csv"),
    [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
)
```

Alert rule: tile **Total Revenue**, condition **Above**, threshold **50000000**, at most once an hour, email on.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | 2 items in workspace; Total Revenue $50,613,219.96 in the Service |
| B | 6 tiles; alert set on Total Revenue above $50,000,000 (fires because $50,613,219.96 > $50,000,000) |
| C1 | One failed refresh; error names the data source path and the gateway |
| C2 | (Fix 2) Completed refresh; Total Revenue unchanged at $50,613,219.96 |
| C3 | Notes contain both fixes and a production recommendation |
| D | App with 2 items; change visible only after Update app |
| E | At least one direct-access entry; subscription `Meridian daily` |
| F | Promoted badge on `Meridian Sales` |
| Offline | PDF with all visible pages; plan with correct roles, threshold, both fixes |
