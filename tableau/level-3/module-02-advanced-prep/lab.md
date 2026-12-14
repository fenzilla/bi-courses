# Lab 02: The Meridian production flow

**Course:** Tableau · Level 3 · Module 02
**Time:** 90 minutes (Part A ≈ 15 min, Part B ≈ 20 min, Part C ≈ 20 min, Part D ≈ 15 min, Part E ≈ 10 min, Part F ≈ 10 min). Part E can be finished after class; its scripts run offline.
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "The Level 2 flow is good, but it runs when somebody remembers to run it, from whoever's laptop has the files. I need it on a schedule, loading only the new month, and I need to know when it breaks." Priya Natarajan, Head of E-commerce, adds: "While you are in there, score every customer on recency, frequency and spend so my team can target the right ones, and get the 300,000 web sessions into a Hyper file every night without anyone clicking."
**You will build:** Two Prep flows and three Python scripts. `Meridian-L3-M02.tfl` is the Level 2 flow, parameterised (`InputFolder`, `RunYear`) and extended with a TabPy script step that scores customers (RFM) and publishes **Meridian Customers (RFM)**. `Meridian-L3-M02-sales.tfl` is a new flow that unions the `sales_monthly/` folder with incremental refresh into `sales_clean` and publishes **Meridian Sales (Clean)**. `snippets/rfm_score.py` is the script step; `snippets/build_hyper.py` builds `web_sessions.hyper` with pantab; `snippets/publish_datasource.py` publishes it with tableauserverclient. Both flows run on Prep Conductor, the second as a linked task after the first.
**Start from:** `Meridian-L2-M02.tfl` (the Level 2 flow). Module 1's published source *Meridian Sales (Certified)* is not needed. (See *Rejoining* below.)
**Save as:** `Meridian-L3-M02.tfl`, `Meridian-L3-M02-sales.tfl`, the `snippets/` folder, and `Meridian-L3-M02.twbx`.

## Before you start

- Files needed:
  - `shared-data/data/L1-core/sales_monthly/` (58 files, `sales_2022-01.csv` … `sales_2026-10.csv`)
  - `shared-data/data/L1-core/sales_all.csv`, `customers_regional/*.csv`, `messy/products_export_raw.csv`, `category_managers.csv` (the inputs of the Level 2 flow)
  - `shared-data/data/L3-enterprise/web_sessions.csv` (300,000 rows)
  - This module's `snippets/`: `sales_2026-11.csv` (40 new order lines you drop into the folder in Part B), `rfm_score.py`, `build_hyper.py`, `publish_datasource.py`
- Software: **Tableau Prep Builder 2025.x** and **Tableau Desktop 2025.x** (Creator). **Python 3.9+** with `pandas`; for Part C also `tabpy`; for the real (non dry-run) Part E also `pantab` and `tableauserverclient`. A **Tableau Cloud** site with projects **Dev** and **Prod** (create them if you own the site). The **Data Management** add-on is needed for schedules and linked tasks in Part D; the lab gives a fallback.
- Concepts from the lecture this lab exercises, in order: publishing and Conductor (slides "The production chain, with the clock attached", "Publishing a flow to Tableau Cloud", "What Prep Conductor adds", "Who can do what, and where"), parameters ("Flow parameters", demo "Demo: parameterise and run with prompts"), incremental refresh ("Incremental refresh in a flow"), wildcard unions and drift ("Wildcard unions and schema drift", "Silent drift versus loud failure"), script steps and TabPy ("Script steps: Python (TabPy) and R (Rserve)", "The get_output_schema contract", "Connecting Prep to TabPy"), published outputs ("Writing outputs to a database"), promotion ("Versioning and promotion: Dev → Test → Prod"), pantab ("pantab: a DataFrame becomes a .hyper"), tableauserverclient ("tableauserverclient: sign in with a PAT, publish, refresh"), monitoring and the failure playbook ("Monitoring: what to watch and where", "When a run fails: the playbook").
- Version note: dialog labels follow Prep Builder 2024–2025 releases. Where a label differs on your release, the Tableau Help pages linked on the resources slide are authoritative. Date-typed parameters exist only in 2023.2 and later; this lab uses a Number for `RunYear` so it works everywhere.
- **Work on a copy of the data folder.** Parts B and F add files to `sales_monthly/`. Copy `shared-data/data/L1-core` to a working folder (for example `C:\meridian\L1-core` or `~/meridian/L1-core`) and point `InputFolder` at the copy. The wrap-up tells you how to leave it clean.

### Rejoining if you don't have the previous file

Open Prep Builder and rebuild the two branches this lab touches from Lab L2-02: (1) **Sales** input on `sales_all.csv` → clean step **Add Month** with `DATETRUNC("month", [OrderDate])` → aggregate **Store Month** (group StoreID, Month; SUM LineTotal → Revenue, COUNTD OrderID → Orders) → clean **Store Month Out** → CSV output `store_month.csv`; (2) the three regional customer inputs conformed and unioned into **Union Customers** (24,000 rows; formulas in the L2-02 answer key). The products branch is not used today. Save as `Meridian-L2-M02.tfl` and continue.

---

## Part A: Parameterise the Level 2 flow (≈15 min)

### A1. `InputFolder` in every input path

1. Open **Tableau Prep Builder** → **Open a Flow** → `Meridian-L2-M02.tfl`. **File → Save As** → `Meridian-L3-M02.tfl`.
2. On the toolbar click the **Parameters** icon (the `(P)` button, left of Run Flow) → **Create Parameter**. Name **InputFolder**, Data type **String**, Current value: the full path of your working copy of `L1-core` (e.g. `C:\meridian\L1-core`, no trailing slash). Allowable values **All**. Leave **Require selection at run time** unticked. Click **OK**.
3. Click the **Sales** input step. In the **Settings** tab, find the file path (**File path** or the connection line under *Connections*). Click the **parameter icon** beside it (a small `(P)`; in some releases it is in the field's **⋯** menu → **Insert Parameter**) and choose **InputFolder**. Delete the hard-coded folder portion so the path reads:

```text
<InputFolder>\sales_all.csv
```

   On macOS use `/` instead of `\`. The preview under the path shows the resolved file; the row count should not change.
4. Still on the **Sales** input step, in the field list **tick `CustomerID`** (Lab L2-02 unticked everything but OrderID, OrderDate, StoreID and LineTotal). Part C needs it.
5. Repeat step 3 for the other input steps: **West** → `<InputFolder>\customers_regional\customers_west.csv`, **Central**, **East**, **products_export_raw** → `<InputFolder>\messy\products_export_raw.csv`, **Category Managers** → `<InputFolder>\category_managers.csv`.
6. Click any downstream step. Nothing should show an error badge. If an input shows a red exclamation, open its Settings: a typo in the path or a missing backslash after `<InputFolder>` is the usual cause.

> 📷 _Screenshot: the Sales input step's Settings tab with the file path reading `<InputFolder>\sales_all.csv` and the parameter list showing InputFolder = your folder._

### A2. `RunYear` in a filter and an output name

7. **Parameters → Create Parameter**: name **RunYear**, type **Number (whole)**, Current value **2025**, Allowable values **All**. Tick **Require selection at run time** (if your release has no such option, the run will simply use the current value; set it to 2025). **OK**.
8. Click the **Add Month** clean step (the Store Month branch). On the step toolbar click **Filter Values** → **Calculation** (or **⋯ → Filter → Calculation…**). Enter:

```text
YEAR([OrderDate]) = [RunYear]
```

   Click **Save**. The profile pane now shows 2025 only (sample permitting). This filters the store-month branch only; the customer-scoring branch you add in Part C hangs off the Sales input *above* this step and sees every year.
9. Click the **store_month.csv** output step. In the output pane, click the parameter icon beside the file name and insert **RunYear** so the name reads:

```text
store_month_<RunYear>.csv
```

   Leave the Hyper output's name unchanged for now.
10. Click **Run Flow ▶ → the store_month CSV output**. Because `RunYear` requires selection, a **Parameters** dialog opens first. Keep **2025** and click **Run**. The run summary names the file written.
11. Run the same output again and enter **2026**. Two CSVs now exist in your output folder.

> 📷 _Screenshot: the Run Flow parameter prompt showing RunYear = 2025, and the output pane with the file name `store_month_<RunYear>.csv`._

> ✅ **Checkpoint A:** `store_month_2025.csv` has **475** rows; SUM(Revenue) **$11,815,659.61**; SUM(Orders) **25,485**. `store_month_2026.csv` has **400** rows (40 stores × 10 months); SUM(Revenue) **$10,757,140.20**; SUM(Orders) **21,946**. Method: pandas groupby StoreID × month on `sales_all.csv` filtered to the year; 2025 and 2026 revenue match the *Revenue by year* table in `REFERENCE_NUMBERS.md`. Open a CSV in a text editor or Desktop to read the row count.

---

## Part B: Incremental refresh over `sales_monthly/` (≈20 min)

This is a **second flow**, kept separate so its schedule and incremental settings are independent.

### B1. Wildcard union input

12. **File → New** (a new flow). **Connect to Data → To a File → Text file** → your working copy `L1-core\sales_monthly\sales_2022-01.csv`.
13. Create the parameter again (parameters belong to a flow): **Parameters → Create Parameter** → **InputFolder**, String, your `L1-core` path, Allowable values All.
14. Click the input step. In the Settings tab, open the **Tables** sub-tab (next to **Settings / Tables / Data Sample / Changes**). Select **Union multiple tables**. **Search in:** the `sales_monthly` folder (replace the folder part with the parameter so it reads `<InputFolder>\sales_monthly`); **Include subfolders:** off; **Matching Pattern:** 

```text
sales_*.csv
```

   Click **Apply**. The step name changes to the folder or keeps the first file's name; rename it **Sales Monthly**.
15. Read the input: **58 tables**, **15 fields** (the 13 sales columns plus **File Paths** and **Table Names**). Open the **Data Sample** tab and choose **Use all data** for this lab so the profile counts match the checkpoints during design (a 170k-row file is fine; return to sampling for bigger inputs).
16. Check the types: **OrderDate** and **ShipDate** should be Date; **ProductID** Number (whole); **Discount**, **UnitPrice**, **LineTotal**, **LineCost** Number (decimal). Fix any guess with the type icon.

> ✅ **Checkpoint B1:** The input step shows **169,502 rows**, **58** tables. Method: `wc -l` over the 58 files minus headers; equals `sales_all.csv`.

### B2. A check step and the output

17. **+** after *Sales Monthly* → **Clean Step**, name it **Conform Sales**. Create a calculated field **Null StoreID**:

```text
IF ISNULL([StoreID]) THEN 1 ELSE 0 END
```

   Its card shows one value, **0**, with 169,502 rows. This is the "make silent failures loud" check from the lecture; Part F shows it fire.
18. **+** after *Conform Sales* → **Output**. **Save to file**, type **Tableau Data Extract (.hyper)**, name **sales_clean.hyper**, write option **Create table**. Rename the step **Out sales_clean**.
19. **Run Flow ▶** (all outputs). This first run is a full load: the summary reports **169,502 rows** written.

### B3. Switch on incremental refresh

20. Click the **Sales Monthly** input step. In the Settings tab find **Set up Incremental Refresh** (in some releases a toggle labelled **Enable incremental refresh**) and switch it **on**.
21. **Input field:** choose **OrderDate**. (Only date, datetime and number fields are offered; this is the value Prep compares.)
22. **Output:** choose **Out sales_clean**. **Output field:** **OrderDate**. (Prep reads MAX(OrderDate) from this field in the existing output.)
23. Click the **Out sales_clean** output step. Change **Write Options** to **Append to table**. If you leave *Create table*, every run overwrites the file and incremental has nothing to compare against.
24. Open the **Run Flow ▶** drop-down. It now offers **Incremental refresh** and **Full refresh**. Choose **Incremental refresh**. The summary reports **0 rows** written (nothing in the folder is newer than 2026-10-31).
25. Copy this module's `snippets/sales_2026-11.csv` into your working `sales_monthly/` folder. Right-click the **Sales Monthly** input step → **Refresh**; the Tables tab now lists **59** files.
26. **Run Flow ▶ → Incremental refresh** again. The summary reports **40 rows** written.

> 📷 _Screenshot: the input step's incremental refresh settings (Input field OrderDate → Output Out sales_clean, field OrderDate) and a run summary line reading 40 rows._

27. **File → Save As** → `Meridian-L3-M02-sales.tfl`.
28. Verify in **Tableau Desktop**: **Connect → To a File → More…** → `sales_clean.hyper`. On a sheet, drag the table's **Count** to Text, then **OrderDate** (MAX) and **LineTotal** (SUM).

> ✅ **Checkpoint B:** Run 1: **169,502** rows. Run 2 (incremental): **0** rows. Run 3 after the drop-in: **40** rows. `sales_clean.hyper` now holds **169,542 rows**, MAX(OrderDate) **2026-11-18**, SUM(LineTotal) **$50,626,243.10** (= $50,613,219.96 + $13,023.14), **23** new orders (SO-208801 … SO-208823; Module 1's `new_rows_2026-11.csv` uses SO-208696 … SO-208709, so the two test files never collide). Method: pandas concat of the 59 files; the 40 new rows use real CustomerIDs, ProductIDs (Active products, UnitPrice = ListPrice) and StoreIDs, LineTotal = Quantity × UnitPrice × (1 − Discount) rounded to cents.

> ℹ️ If your release greys out incremental refresh on a wildcard-union input, point the input at the single file `sales_all.csv` for steps 20–24, then add `sales_2026-11.csv` as a second input unioned in a **Union** step. The incremental mechanics (max value in output, strictly greater, Append) are the same; the row counts above still hold.

---

## Part C: A TabPy script step that scores customers (≈20 min)

Back in **`Meridian-L3-M02.tfl`** (File → Open Recent).

### C1. Aggregate to one row per customer

29. Click the **Sales** input step and click **+** → **Aggregate**. (This creates a second branch off the input, parallel to *Add Month*, so the `RunYear` filter does not apply.) Name it **Customer RFM Input**.
30. Drag **CustomerID** into **Grouped Fields**. Into **Aggregated Fields** drag **OrderDate** and set its aggregation to **MAX**; drag **OrderID** and set **Count Distinct**; drag **LineTotal** and keep **SUM**.
31. **+** → **Clean Step**, name it **Name RFM Fields**. Rename **OrderDate → LastOrderDate**, **OrderID → Orders**, **LineTotal → Revenue**. Check types: LastOrderDate Date, Orders Number (whole), Revenue Number (decimal). Field order: CustomerID, LastOrderDate, Orders, Revenue.

> ✅ **Checkpoint C1:** **22,726 rows** (customers who purchased; `REFERENCE_NUMBERS.md` grand totals). SUM(Revenue) **$50,613,219.96**; MAX(LastOrderDate) **2026-10-31**. If you see fewer rows, the Sales input is sampled: Data Sample → **Use all data**, or trust Run Flow.

### C2. Start TabPy and connect Prep

32. In a terminal, in the Python environment that has pandas:

```bash
pip install tabpy pandas
tabpy
```

   TabPy prints `Web service listening on port 9004`. Leave this terminal open.
33. In Prep Builder: **Help → Settings and Performance → Manage Analytics Extension Connection**. Select **Tableau Python (TabPy) Server**; **Server** `localhost`, **Port** `9004`; leave **Sign in with a username and password** unticked (a local TabPy with no password file accepts anonymous calls); **Require SSL** unticked. Click **Sign In** (or **OK**). Prep shows the connection as established.
34. Run the script standalone first, so you know the numbers Prep must reproduce. From the repo root:

```bash
python3 -I tableau/level-3/module-02-advanced-prep/snippets/rfm_score.py shared-data/data/L1-core/sales_all.csv
```

   It aggregates exactly like step 30, calls the same function Prep will call, asserts the schema contract and prints the segment counts in Checkpoint C.

### C3. The script step

35. **+** after *Name RFM Fields* → **Script**. In the script pane: **Connection type** → **Tableau Python (TabPy) Server**. **File name** → **Browse** → `snippets/rfm_score.py`. **Function name** → type `rfm_score` exactly. Name the step **Score RFM**.
36. Prep calls `get_output_schema()` and then runs `rfm_score` on the step's rows (the sample while designing). The profile pane shows the **10** output fields: `CustomerID, Recency, Frequency, Monetary, R, F, M, RFM Score, RFM Segment, Scored As Of`. Open the **RFM Segment** card: seven values.
37. How the script scores (read `snippets/rfm_score.py`): **Recency** = days from each customer's `LastOrderDate` to the latest `LastOrderDate` in the data (2026-10-31); **Frequency** = `Orders`; **Monetary** = `Revenue`. Each is ranked (ties broken by CustomerID) and cut into five equal bands → scores 1–5, with **R = 5 for the most recent**. Segments:

```text
Champions       R ≥ 4 and F ≥ 4 and M ≥ 4
Loyal           F ≥ 4 (not Champions)
Big Spenders    M ≥ 4 (not above)
Recent          R ≥ 4 (not above)
At Risk         R ≤ 2 and (F ≥ 3 or M ≥ 3)
Lost            R ≤ 2 (the rest)
Needs Attention everything else (R = 3 with low F and M)
```

> 📷 _Screenshot: the Score RFM script step with Connection type TabPy, file rfm_score.py, function rfm_score, and the profile pane showing the RFM Segment card with seven values._

### C4. Join back to all 24,000 customers

38. Drag the **Union Customers** step (from Lab L2-02 Part B) onto **Score RFM** and release on **Join**. Name it **Join RFM**. Join clause **CustomerID = CustomerID**. Join type **Left** with *Union Customers* on the left (click **Swap** if needed). Summary of Join Results: left **24,000** included, right **22,726** included; **1,274** customers have no match.
39. **+** → **Clean Step**, name it **Customers RFM Out**. Remove the duplicate **CustomerID-1** and **Table Names** (if still present). Create calculated field **RFM Segment Final**:

```text
IFNULL([RFM Segment], "Never purchased")
```

   Remove **RFM Segment** and rename **RFM Segment Final → RFM Segment**.
40. **+** → **Output**: **Save to file**, **.hyper**, name **customers_rfm.hyper**, **Create table**. Rename the step **Out Customers RFM**. **Run Flow ▶** for this output (enter any RunYear at the prompt; it does not affect this branch). **File → Save**.

> ✅ **Checkpoint C:** `customers_rfm.hyper` has **24,000 rows**. RFM Segment counts: **Loyal 5,687 · Lost 3,573 · Recent 3,493 · Champions 3,404 · Big Spenders 2,644 · Needs Attention 2,026 · At Risk 1,899 · Never purchased 1,274** (scored customers 22,726). Each of R, F, M has **4,545** customers in bands 1–4 and **4,546** in band 5. SUM(Monetary) **$50,613,219.96**; **775** customers score 555; **1,099** score 111. Method: `python3 -I snippets/rfm_score.py` (pandas; quintile = ceil(rank × 5 ÷ 22,726) with ties broken by CustomerID). If Prep's counts differ by a handful, your TabPy sample ran; run the output, not the preview. If they differ widely, check step 31's field names: the script reads `CustomerID`, `LastOrderDate`, `Orders`, `Revenue`.

---

## Part D: Publish, schedule, link (≈15 min)

### D1. Published data source outputs

41. In **`Meridian-L3-M02.tfl`** click **Out Customers RFM**. Change **Save output to** → **Publish as data source**. **Server:** sign in to your Tableau Cloud site (**Server → Sign In** if prompted). **Project:** **Prod**. **Name:** `Meridian Customers (RFM)`. **Description:** "One row per customer with RFM scores and segment; rebuilt nightly by Meridian-L3-M02 after the sales flow." **Write Options:** **Replace data**.
    *Why not Append?* Scores are recomputed for every customer on every run (a customer who buys today moves segment), so the whole table is replaced. Incremental refresh belongs on the sales table in the next step, where rows only ever arrive.
42. Open **`Meridian-L3-M02-sales.tfl`**. Click **Out sales_clean**. Add a **second output** from *Conform Sales* (keep the local Hyper for checking): **Publish as data source**, project **Prod**, name `Meridian Sales (Clean)`, **Write Options: Append to table**. Click the **Sales Monthly** input, open its incremental refresh settings and add this output too: **Output** `Meridian Sales (Clean)`, **Output field** `OrderDate`. Run it once with **Full refresh** to create the published table (169,542 rows), then save.

### D2. Publish both flows

43. In each flow: **Server → Publish Flow**. **Project: Dev** first (promotion to Prod is Stretch 2). The dialog lists the file inputs; because Cloud cannot read your folder, choose the option to **upload** (embed) each file, or, if you keep the data in cloud storage your site can reach, repoint the inputs now. Set the **InputFolder** parameter value for the server as prompted (for embedded files the value is ignored). Publish `Meridian-L3-M02-sales` and `Meridian-L3-M02`.
44. On Tableau Cloud open each flow's page. Click **Run Now** on `Meridian-L3-M02-sales` and wait; **Run History** shows a run with rows per output.
45. `Meridian-L3-M02` contains a script step, so it runs on the site only if an admin has set **Settings → Extensions → Analytics Extensions** to a TabPy the site can reach over HTTPS with credentials. If your site has none (the usual case for a trial), use the fallback below.

### D3. Schedule and link (needs Data Management)

46. Flow page of `Meridian-L3-M02-sales` → **Scheduled Tasks → New Task**. Schedule **Daily**, 02:00 in your time zone; refresh type **Incremental refresh**; parameter values as published. **Create Task**.
47. **Scheduled Tasks → New Linked Task**. Step 1: `Meridian-L3-M02-sales` (Incremental). Step 2: `Meridian-L3-M02` (Full), output `Meridian Customers (RFM)`. Under *If this task fails*: **Stop remaining tasks**. Same daily schedule. **Create**. (A linked task replaces the single task from step 46; delete the single one if the site now shows both.)
48. Flow page → **⋯ → Subscribe** (or **Notifications**): add yourself for failure emails; check with the site admin that **Settings → General → Manage Notifications → Flow run failures** is on.

**Fallback without Data Management or without a site analytics extension.** Run both flows from Prep Builder on your laptop in order: `Meridian-L3-M02-sales` (Incremental refresh) then `Meridian-L3-M02` (Run Flow → All outputs). Prep Builder is signed in to the site, so the *Publish as data source* outputs write to the Prod project exactly as Conductor would. Record the dependency in each flow's description on the site ("Run after Meridian-L3-M02-sales").

### D4. Verify and save the workbook

49. **Tableau Desktop → Connect → Tableau Server** (your Cloud site) → **Meridian Customers (RFM)**. New sheet: **RFM Segment** to Rows, **CNT(Customers)** (or the table's Count) to Columns; sort descending. Rename the sheet **RFM Segments**.
50. **Data → New Data Source → Tableau Server → Meridian Sales (Clean)**. Sheet **Sales Clean Check**: table Count, MAX(OrderDate), SUM(LineTotal) on Text.
51. **File → Save As** → `Meridian-L3-M02.twbx`.

> ✅ **Checkpoint D:** On the site, project **Prod** lists **Meridian Customers (RFM)** (24,000 rows; the RFM Segments bar chart shows Loyal 5,687 at the top and Never purchased 1,274) and **Meridian Sales (Clean)** (169,542 rows, MAX(OrderDate) 2026-11-18, SUM(LineTotal) $50,626,243.10). `Meridian-L3-M02-sales` shows at least one successful run in **Run History**; with Data Management, a **Linked Task** with two steps exists.

---

## Part E: Hyper and publish from Python (≈10 min; finish after class if needed)

52. Dry run first; it needs only pandas and writes nothing:

```bash
cd <repo root>
python3 -I tableau/level-3/module-02-advanced-prep/snippets/build_hyper.py \
    --csv shared-data/data/L3-enterprise/web_sessions.csv --out web_sessions.hyper --dry-run
```

   Read the schema it prints: `SessionStart datetime64`, `PagesViewed int64`, `AddedToCart bool`, `CustomerID string` with 126,000 identified sessions.
53. Real run: `pip install pantab`, then the same command without `--dry-run`. The script writes the file, reads it back with `pantab.frame_from_hyper` and prints the count.
54. Open `web_sessions.hyper` in Desktop (**Connect → More…**). Drag the table's **Count** to Text; add **Device** to Rows.
55. Publish, dry run:

```bash
python3 -I tableau/level-3/module-02-advanced-prep/snippets/publish_datasource.py \
    --server https://10ax.online.tableau.com --site <your-site-content-url> \
    --project Dev --name "Meridian Web Sessions" --file web_sessions.hyper --refresh --dry-run
```

   It prints the eight calls it would make (PAT sign-in, project lookup, publish with `Overwrite`, refresh, sign-out) and exits.
56. Real run: in Tableau Cloud, **My Account Settings → Personal Access Tokens → Create Token**, name `meridian-lab`. Export it, never paste it into a script:

```bash
export TABLEAU_PAT_NAME=meridian-lab
export TABLEAU_PAT_SECRET='<the token value>'     # Windows PowerShell: $env:TABLEAU_PAT_SECRET='...'
pip install tableauserverclient
```

   Run the publish command without `--dry-run`. The output lists the published id and the refresh job id (for a Hyper you just uploaded the refresh is instant and harmless).

> ✅ **Checkpoint E:** `build_hyper.py` reports **300,000 rows**, 11 columns, SessionStart 2025-01-01 00:06:49 → 2026-10-31 23:54:21; in Desktop, Count = **300,000**, by Device **Mobile 174,078 · Desktop 105,078 · Tablet 20,844** (`REFERENCE_NUMBERS.md`, Level 3 facts). After publishing, project **Dev** lists **Meridian Web Sessions**. Dry-run outputs end with `[dry-run]` and create no file and no network call.

---

## Part F: Failure drill (≈10 min)

Two kinds of failure: the one that stays silent and the one that stops the run. Write both up in a short **failure log** (what you saw, the cause, the fix, the prevention). Do this in your working copy of the data, not in `shared-data/`.

### F1. Silent drift in the union

57. Copy `sales_2026-11.csv` in your working `sales_monthly/` folder to **`sales_2026-12.csv`**. Open the copy in a text editor. In the header, change `StoreID` to **`Store ID`** (with a space). Replace every `2026-11-` with `2026-12-` so the rows are new to the incremental field. Save.
58. In `Meridian-L3-M02-sales.tfl`, right-click **Sales Monthly** → **Refresh**. Open the **Tables** tab: 60 files. Open the **Mismatched Fields** list on the input step (the Settings area shows a count such as "2 mismatched fields" with a **Show only mismatched fields** filter): **Store ID** is present in 1 of 60 tables and **StoreID** in 59.
59. Click **Conform Sales**. The **Null StoreID** card now shows two values: **0** and **1**, with **40** rows at 1. Nothing is red. This is the silent failure: without that card you would notice nothing until a dashboard showed a blank store.
60. **Run Flow ▶ → Incremental refresh**. Summary: **40 rows** written. `sales_clean.hyper` now has 169,582 rows, 40 of them with a null StoreID. Log it: *symptom*: 40 new rows with null StoreID, no error; *cause*: header renamed to `Store ID` in `sales_2026-12.csv`; *detected by*: the Null StoreID check (and Mismatched Fields).
61. Fix in the flow: on the input step's mismatched field list, select **Store ID** and **StoreID** and choose **Merge Fields** (drag one onto the other, or **⋯ → Merge Fields**). The Null StoreID card returns to a single **0**.
62. The already-appended bad rows do not fix themselves: incremental refresh never revisits them. **Run Flow ▶ → Full refresh**. Summary: **169,582 rows** written, Null StoreID = 0 for all rows. Log the prevention: the producer's layout is documented in the data source description, and the Null StoreID check stays in the flow.

### F2. A loud failure in a join

63. In your working copy, open `category_managers.csv` and change the header `Category` to **`Product Category`**. Save.
64. In `Meridian-L3-M02.tfl`, right-click the **Category Managers** input → **Refresh**. The **Join Managers** step shows a red error badge, and so does every step downstream of it; the join clause reads `Category = Category` with the right side flagged as missing. Hover the badge: Prep reports that a field the join needs is not found (wording varies by release; copy the exact text into your log).
65. **Run Flow ▶ → Out Products hyper**. The run fails; the error names the step and the missing field. On Conductor this is the run that would turn red in Run History and send the failure email.
66. Fix: restore the header in the file (the upstream fix) and **Refresh** the input; the badges clear. If you *could not* change the file, the in-flow fix is a clean step between the input and the join that renames **Product Category → Category**.
67. **Check for suspended tasks.** On Tableau Cloud, a scheduled task that fails several times in a row is **suspended**. Flow page → **Scheduled Tasks**: if any task shows *Suspended*, open **⋯ → Resume**. Note this as the last line of the playbook: a flow nobody resumes stays off.

> ✅ **Checkpoint F:** F1: Null StoreID = 1 for **40** rows after the drift, **0** after the merge and full refresh; `sales_clean.hyper` = **169,582** rows (169,502 + 40 + 40), SUM(LineTotal) **$50,639,266.24**. F2: the Join Managers step shows an error badge; the run fails; after the header is restored, **343** rows with **0** null CategoryManager (Lab L2-02 Checkpoint C2). Method: pandas; the December copy is the November file re-dated, so it adds another $13,023.14.

---

## Wrap-up

- Save `Meridian-L3-M02.tfl`, `Meridian-L3-M02-sales.tfl`, `snippets/`, your failure log, and `Meridian-L3-M02.twbx`.
- **Leave the data clean:** delete `sales_2026-12.csv` and `sales_2026-11.csv` from your working `sales_monthly/` (back to 58 files), restore the `Category` header in `category_managers.csv`, and run `Meridian-L3-M02-sales` with **Full refresh** once so `sales_clean` returns to 169,502 rows. Never edit `shared-data/data/`.
- What you built: two parameterised flows (InputFolder, RunYear with a run-time prompt); an incrementally refreshed sales table proven with runs of 169,502 → 0 → 40 rows; a TabPy script step with a `get_output_schema` contract scoring 22,726 customers into seven segments and joined to all 24,000; published sources *Meridian Customers (RFM)* and *Meridian Sales (Clean)* in Prod, scheduled and linked on Conductor (or run manually); a pantab-built 300,000-row Hyper published with tableauserverclient; and a documented silent and loud failure with fixes.
- What's next: Module 3 (Advanced dashboard design and design systems) opens `Meridian-L3-M01.twbx` (the Module 1 workbook on *Meridian Sales (Certified)*; `Meridian-L3-M02.twbx` is a check workbook, not a link in the chain) and builds the Meridian component library and template dashboards. *Meridian Customers (RFM)* and *Meridian Sales (Clean)* return in the Module 10 capstone.

## Stretch goals

1. **A date-driven RunYear.** Replace the number parameter with a calculated default: create a parameter **AsOfDate** (Date type, 2023.2+) and filter `YEAR([OrderDate]) = YEAR([AsOfDate])`; set it to 2026-10-31. — *Answer:* same as RunYear = 2026: **400 rows**, **$10,757,140.20**. On releases without date parameters, keep RunYear and note in the flow description that Conductor stores one value per task, so a 2025 task and a 2026 task of the same flow can coexist.
2. **Promote Dev → Prod.** Publish `Meridian-L3-M02-sales` a second time into project **Prod** with the same name; on the Prod flow set the InputFolder parameter to the production path (or re-embed the files) and move the schedule to the Prod copy. Open **⋯ → Revision History** on the Dev flow. — *Answer:* two flows with the same name in two projects is normal and intended; permissions on Prod should allow only the platform team to publish (Project → Permissions → lock to project). Revision History lists one entry per publish and offers **Restore**; the Dev copy keeps its history after you publish Prod.
3. **Yesterday's failures in one script.** Using tableauserverclient, list flow runs: after signing in as in `publish_datasource.py`, call `runs, _ = server.flow_runs.get()` and print `run.flow_id, run.status, run.started_at, run.completed_at` for each; filter `status != "Success"`. — *Answer:* after Part F2 on Conductor you see one `Failed` run for `Meridian-L3-M02` with the missing-field text; on a site where everything succeeded the list is empty. Extend it with the row-count check from the lecture (compare `completed_at` dates to trading days) and schedule it with your OS scheduler.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Input step turns red after inserting `<InputFolder>` | Missing `\` (or `/`) between the parameter and the file name, or a trailing slash in the parameter value | Path must read `<InputFolder>\sales_all.csv`; parameter value has no trailing slash |
| Run Flow does not prompt for RunYear | **Require selection at run time** unticked, or an older release without the option | Tick it in the parameter's edit dialog; otherwise set Current value before each run |
| Second incremental run writes 169,502 rows, not 0 | Output write option still **Create table**, or the output was deleted/moved | Set **Append to table**; keep `sales_clean.hyper` where the output points |
| Incremental run after the drop-in writes 0 rows | Input not refreshed (59 files not seen), or the new file's dates are not later than 2026-10-31 | Right-click input → **Refresh**; check `OrderDate` values in the file |
| Script step error before any run: schema or type mismatch | `get_output_schema()` columns differ from what `rfm_score` returns, or step 31 field names differ from `CustomerID, LastOrderDate, Orders, Revenue` | Run `python3 -I snippets/rfm_score.py` (it asserts the contract); fix the renames in *Name RFM Fields* |
| Script step: connection refused / cannot reach TabPy | `tabpy` not running, or Prep connected to a different port | Keep the `tabpy` terminal open; **Help → Settings and Performance → Manage Analytics Extension Connection** → localhost 9004 |
| Published flow with the script step fails on Cloud | Site has no Analytics Extension configured, or it cannot reach your TabPy | Use the Part D fallback (run from Prep Builder); ask the admin about **Settings → Extensions → Analytics Extensions** |
| `build_hyper.py` real run: `ModuleNotFoundError: pantab` | Not installed in the Python you ran | `pip install pantab` in that environment; dry-run needs only pandas |
| `publish_datasource.py`: 401 or "sign in failed" | PAT expired (unused tokens expire after 15 days), wrong `--site`, or env vars not set | Create a new token; `--site` is the content URL after `/site/`; `echo $TABLEAU_PAT_NAME` |

## Answer key

All formulas and settings used in this lab, in order:

```text
// A1 — input paths (one per input step)
<InputFolder>\sales_all.csv
<InputFolder>\customers_regional\customers_west.csv   (and _central, _east)
<InputFolder>\messy\products_export_raw.csv
<InputFolder>\category_managers.csv

// A2 — Add Month step filter (Filter Values → Calculation)
YEAR([OrderDate]) = [RunYear]
// A2 — CSV output name
store_month_<RunYear>.csv

// B1 — wildcard union: Search in <InputFolder>\sales_monthly, pattern
sales_*.csv
// B2 — Conform Sales check
Null StoreID = IF ISNULL([StoreID]) THEN 1 ELSE 0 END
// B3 — incremental refresh: input field OrderDate → output Out sales_clean,
//      output field OrderDate; output write option Append to table

// C1 — aggregate Customer RFM Input: Grouped = CustomerID;
//      Aggregated = MAX(OrderDate) → LastOrderDate, COUNTD(OrderID) → Orders,
//      SUM(LineTotal) → Revenue
// C3 — script step: TabPy, file snippets/rfm_score.py, function rfm_score
//      (schema: get_output_schema in the same file)
// C4 — Customers RFM Out
RFM Segment Final = IFNULL([RFM Segment], "Never purchased")

// D1 — outputs: Publish as data source, project Prod
//      Meridian Customers (RFM): Replace data
//      Meridian Sales (Clean):   Append to table (+ incremental on OrderDate)
```

```python
# C — the contract Prep checks before running (from snippets/rfm_score.py)
def get_output_schema():
    return pd.DataFrame({
        "CustomerID": prep_string(), "Recency": prep_int(),
        "Frequency": prep_int(),     "Monetary": prep_decimal(),
        "R": prep_int(), "F": prep_int(), "M": prep_int(),
        "RFM Score": prep_string(),  "RFM Segment": prep_string(),
        "Scored As Of": prep_string()})
```

```bash
# E — commands
python3 -I snippets/build_hyper.py --csv shared-data/data/L3-enterprise/web_sessions.csv --out web_sessions.hyper [--dry-run]
python3 -I snippets/publish_datasource.py --server <url> --site <content-url> --project Dev \
    --name "Meridian Web Sessions" --file web_sessions.hyper --refresh [--dry-run]
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | 2025: 475 rows · $11,815,659.61 · 25,485 orders; 2026: 400 rows · $10,757,140.20 · 21,946 orders |
| B1 | 169,502 rows from 58 files |
| B | runs: 169,502 → 0 → 40; `sales_clean` 169,542 rows; MAX(OrderDate) 2026-11-18; $50,626,243.10; 23 new orders SO-208801…SO-208823 |
| C1 | 22,726 customers; $50,613,219.96; MAX(LastOrderDate) 2026-10-31 |
| C | 24,000 rows; Loyal 5,687 · Lost 3,573 · Recent 3,493 · Champions 3,404 · Big Spenders 2,644 · Needs Attention 2,026 · At Risk 1,899 · Never purchased 1,274; bands 4,545 ×4 + 4,546; 775 × "555", 1,099 × "111" |
| D | Prod: Meridian Customers (RFM) 24,000 rows; Meridian Sales (Clean) 169,542 rows; ≥1 successful run; linked task (Data Management) |
| E | 300,000 rows; Mobile 174,078 · Desktop 105,078 · Tablet 20,844; Dev: Meridian Web Sessions |
| F | F1: 40 null StoreID → 0 after merge + full refresh; 169,582 rows; $50,639,266.24. F2: join error badge, failed run; 343 rows / 0 null managers after the fix |
| Stretch 1 | 400 rows · $10,757,140.20 |
| Stretch 3 | one Failed run for Meridian-L3-M02 after F2 (if run on Conductor) |
