# Lab 10: Security

**Course:** Power BI · Level 2 · Module 10
**Time:** 80–90 minutes (Parts A–D ≈ 55 min; Parts E–F ≈ 30 min)
**Stakeholder request:** Sam Kowalczyk, IT / Data Platform lead, asks: "Before this model goes to Dev → Test → Prod, lock it down: regional managers see their region, store managers see their store and their team, Dana and Marcus see everything, and nobody gets around it by exporting or by being a workspace member."
**You will build:** three RLS roles ("Region Manager" dynamic, "Store Manager" hierarchy, "Executive" unfiltered), a temporary static role for learning, an optional object-level security rule, and a published, tested model in the Dev workspace.
**Start from:** `Meridian-L2-M09.pbix` (or see *Rejoining* below)
**Save as:** `Meridian-L2-M10.pbix`

## Before you start

- Files needed:
  - `shared-data/data/L2-analyst/security_region_access.csv` (7 rows: Email, Region)
  - `shared-data/data/L2-analyst/employees.csv` (already in your model from Module 01)
- Formulas to copy from: `snippets/rls.dax`
- Concepts from the lecture this lab exercises, in order (slide titles quoted): the security layers ("Six layers, top to bottom", "Workspace roles decide more than access", "What row-level security is, and is not"); roles, filter propagation and static vs dynamic ("Roles and filter expressions", "A filter on Stores travels to the many side", "Single direction vs both directions", "Static vs dynamic roles", "The security table pattern, with an All value"); hierarchy RLS and the direction problem ("Hierarchy RLS: a manager sees their subtree", "The direction problem", "Filter Stores directly from the subtree"); testing with View as ("Testing a role properly"); publishing, role membership and the Admin/Member bypass ("Assigning members in the service", "Warning: who RLS does NOT apply to"); role union and no-filter roles ("Roles and filter expressions") and what RLS does not protect ("What RLS does and does not protect"); OLS and column masking ("Object-level security vs row-level security", "Column masking with a measure: the poor man's OLS").
- Optional for Part E: Tabular Editor 2 (free, `tabulareditor.com`) installed so that it appears on Desktop's **External tools** ribbon tab.
- Required for Part F: a Fabric trial, Pro or PPU workspace called **Meridian Dev** (or any workspace where you are Admin). If you have none, read Part F and do the questions at its end.

### Rejoining if you don't have the previous file

Open `Meridian-L2-M01.pbix` or later (anything with Employees, Returns and Targets). If you have only the Level 1 capstone file:

1. **Home → Get data → Text/CSV**, load `L2-analyst/employees.csv`, `returns.csv` and `targets_monthly.csv`.
2. In **Model view**, relate `Employees[StoreID]` → `Stores[StoreID]` (many-to-one, single direction), `Returns[StoreID]` → `Stores[StoreID]`, `Targets[StoreID]` → `Stores[StoreID]`.
3. On Employees add the calculated column from Module 01 (**Table tools → New column**):

```dax
Path = PATH ( Employees[EmployeeID], Employees[ManagerID] )
```

4. Confirm a card with **Total Revenue** = `$50,613,219.96`.

---

## Part A: A static role (≈10 min)

A static role hard-codes the filter. It is the quickest way to learn how roles work and how filters propagate, and it is still the right tool when a fixed audience always sees a fixed slice (for example, an external auditor who only ever sees one region).

1. Open `Meridian-L2-M09.pbix`. In **Report view**, create a new page named **Security test** with a card showing **Total Revenue**, a table of `Stores[Region]` and **Total Revenue**, and a table of `Employees[FullName]`, `Employees[Title]`, `Employees[StoreID]`. Keep this page; you will use it in every part.
2. **Modeling → Manage roles**. Click **New** (the button may read **Create** depending on your release) and name the role `West Only`.
3. In the table list, select **Stores**. Switch to the DAX editor if the dialog opens in the filter-builder view (look for a **Switch to DAX editor** link or toggle) and enter:

```dax
[Region] = "West"
```

4. Click the **check mark** (validate) to confirm the expression is valid, then **Save**.
5. **Modeling → View as**. Tick **West Only** and click **OK**. A yellow banner appears at the top of the report: *Now viewing report as: West Only*.
6. Look at the Security test page. The card should now show only West revenue, the Region table shows a single row, and the Employees table shows only West store staff (why Employees? Because Stores → Employees is one-to-many and the filter flows to the many side).
7. Click **Stop viewing** on the banner.

> 📷 _Screenshot: the View as banner reading "Now viewing report as: West Only" above a card showing $9,223,765.26._

> ✅ **Checkpoint A:** While viewing as **West Only**, **Total Revenue** reads **$9,223,765.26** (REFERENCE_NUMBERS, Revenue by region → West) and the Region table shows only *West*. Without the role, the card is **$50,613,219.96**.

## Part B: Dynamic RLS with a security table (≈20 min)

Static roles do not scale: five regions would mean five roles, and a change of manager means editing the model. A **dynamic** role has one filter expression that reads *who is signed in* (`USERPRINCIPALNAME()`) and looks up what they may see in a **security table**.

### B1. Load the security table

1. **Home → Get data → Text/CSV**, choose `security_region_access.csv`, click **Transform Data**.
2. In Power Query rename the query to `Security Region Access`. Check that **Email** and **Region** are both Text and that there are 7 rows. **Home → Close & Apply**.
3. In **Model view**, drag the new table off to the side. **Do not create a relationship** from it to Stores or to anything else.

Why disconnected? A relationship from `Security Region Access[Region]` to `Stores[Region]` is not possible as one-to-many in the direction you need (the security table is the *many* side: Marcus and Dana both have `All`, and a manager could have several regions), so filtering Stores from it would need a many-to-many or a bidirectional relationship with "Apply security filter in both directions". That works, but it adds a bidirectional path to a model that Module 09 just cleaned up, and the `All` value has no matching store anyway. A disconnected table plus a DAX lookup inside the role filter is simpler, faster and keeps the model shape unchanged.

4. In **Model view**, select the `Security Region Access` table and set **Is hidden** on, so report builders never see it.

### B2. Create the dynamic role

5. **Modeling → Manage roles → New**, name it `Region Manager`.
6. Select the **Stores** table and in the DAX editor enter:

```dax
VAR userRegions =
    CALCULATETABLE (
        VALUES ( 'Security Region Access'[Region] ),
        'Security Region Access'[Email] = USERPRINCIPALNAME ()
    )
RETURN
    IF ( "All" IN userRegions, TRUE (), Stores[Region] IN userRegions )
```

   Read it line by line: `userRegions` is the set of Region values on rows whose Email equals the signed-in user. If that set contains `All`, every Stores row passes (`TRUE()`). Otherwise a Stores row passes only if its Region is in the set. A user who is not in the table gets an empty set, so `"All" IN userRegions` is FALSE and `Stores[Region] IN userRegions` is FALSE: they see **nothing**. That is the behaviour you want: security should fail closed.

7. Validate and **Save**.

### B3. Add a diagnostic measure (temporary)

8. **Home → New measure** on any table:

```dax
Who Am I = USERPRINCIPALNAME ()
```

9. Put it in a card on the Security test page. Without View as it shows your own Windows sign-in or Power BI account.

### B4. Test as each regional manager

10. **Modeling → View as**. Tick **Region Manager** *and* tick **Other user**, then type the first email below. Click **OK**.
11. Read the Total Revenue card and the Who Am I card. Click **Stop viewing** and repeat for each row.

| Other user | Expected Total Revenue | Regions visible |
|---|---|---|
| `catherine.king@meridianoutfitters.example` | $9,223,765.26 | West |
| `kari.anderson@meridianoutfitters.example` | $4,652,022.13 | Mountain |
| `stacie.ross@meridianoutfitters.example` | $6,130,369.16 | Central |
| `luis.brown@meridianoutfitters.example` | $8,720,854.58 | East |
| `benjamin.garcia@meridianoutfitters.example` | $21,886,208.83 | Online |
| `marcus.oyelaran@meridianoutfitters.example` | $50,613,219.96 | all five |
| `nobody@meridianoutfitters.example` | (blank) | none |

> 📷 _Screenshot: View as dialog with "Other user" ticked and catherine.king@meridianoutfitters.example typed, Region Manager checked._

> ✅ **Checkpoint B:** Viewing as **Region Manager** / Other user `luis.brown@meridianoutfitters.example`, **Total Revenue** = **$8,720,854.58** and the Region table shows only *East*. As `marcus.oyelaran@…` the card returns to **$50,613,219.96**. As an unknown email every visual is blank.

Now delete the **West Only** role (**Manage roles → select it → Delete**). It served its purpose; leaving test roles in a production model is a common audit finding.

## Part C: Hierarchy RLS for store managers (≈20 min)

Marcus wants a store manager to see their own store, and a regional manager who happens to be assigned to the same role to see all stores under them. The Employees table has `ManagerID`, and Module 01 gave it a `Path` column such as `E0001|E0002|E0003|E0008` (CEO → VP → Regional Manager West → Heidi Lee, store manager of S001). A manager "sees" every employee whose Path contains the manager's own EmployeeID.

### C1. Filter Employees

1. **Modeling → Manage roles → New**, name it `Store Manager`.
2. Select **Employees** and enter:

```dax
PATHCONTAINS (
    Employees[Path],
    LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () )
)
```

3. Validate, **Save**. **Modeling → View as → Store Manager + Other user** `heidi.lee@meridianoutfitters.example`.
4. Look at the Employees table on the test page: 6 rows (Heidi and her five S001 staff). Now look at the **Total Revenue** card: it still shows **$50,613,219.96**. The Employees filter did not reach Stores or Sales.

### C2. Understand the direction problem

The relationship is `Employees[StoreID]` (many) → `Stores[StoreID]` (one). Security filters, like all filters, flow from the one side to the many side. Filtering Employees therefore filters nothing upstream: Stores is untouched and so is Sales. You have two options:

- **Option 1: bidirectional security.** In **Model view**, open the Employees → Stores relationship, set **Cross filter direction** to **Both** and tick **Apply security filter in both directions**. Now filtering Employees also filters Stores, and Stores filters Sales. It works, but it reintroduces a bidirectional relationship (Module 09 warned about ambiguity and performance), and it couples security to a relationship someone may later change.
- **Option 2: filter Stores directly.** Keep the relationship single-direction and write a second filter, on Stores, that computes the set of StoreIDs in the manager's subtree. This is the approach we take.

5. Click **Stop viewing**.

### C3. Filter Stores directly

6. **Modeling → Manage roles**, select **Store Manager**, now select the **Stores** table and enter:

```dax
VAR me =
    LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () )
RETURN
    Stores[StoreID]
        IN CALCULATETABLE (
            VALUES ( Employees[StoreID] ),
            FILTER ( ALL ( Employees ), PATHCONTAINS ( Employees[Path], me ) )
        )
```

   `me` is the signed-in user's EmployeeID. `FILTER(ALL(Employees), PATHCONTAINS(...))` is the manager's subtree (`ALL` is needed because the role's own Employees filter would otherwise already be applied, which is harmless here but makes the intent explicit). `VALUES(Employees[StoreID])` collapses that subtree to its distinct stores, and the row passes if the Store's ID is in that set. Because Stores → Sales, Stores → Returns and Stores → Targets are all one-to-many, every fact is now filtered too.

7. Validate, **Save**. **View as → Store Manager + Other user** `heidi.lee@meridianoutfitters.example`.

> 📷 _Screenshot: Security test page viewed as Heidi Lee: Total Revenue $772,687.47, Region table shows only West, Employees table shows 6 rows._

> ✅ **Checkpoint C:** As `heidi.lee@meridianoutfitters.example`, **Total Revenue** = **$772,687.47** (computed with pandas: SUM of `LineTotal` in `sales_all.csv` where `StoreID = "S001"`; 2,572 order lines, 1,641 orders) and the Employees table shows 6 rows. As `catherine.king@meridianoutfitters.example` (Regional Manager West, E0003) the same role gives **$9,223,765.26**, because her subtree contains the managers of all 12 West stores, which matches the West region figure exactly. As `marcus.oyelaran@…` the role gives **$50,613,219.96** (his subtree covers all 40 stores, including WEB).

8. Test the hardened variant from `snippets/rls.dax` (it wraps the expression in `IF(ISBLANK(me), FALSE(), ...)`) if you want unknown users to get an explicit empty result rather than relying on `PATHCONTAINS` with a blank item. Either way an unknown email sees no stores.

## Part D: The Executive role (≈5 min)

1. **Modeling → Manage roles → New**, name it `Executive`. Do **not** add any table filter. **Save**.
2. **View as → Executive** (no other user needed): everything is visible.
3. Now tick **both** `Region Manager` and `Executive`, Other user `luis.brown@meridianoutfitters.example`. Total Revenue is **$50,613,219.96**, not $8.7M.

Why have a role with no filter at all? Two reasons.

- **Membership of several roles is a union (OR).** Luis in Region Manager *and* Executive sees everything, because Executive contributes "all rows". So Executive is how you grant a Viewer unrestricted access explicitly, without touching the security table.
- **A Viewer who is in no role sees nothing.** Once a model has at least one role, a read-only user who is not a member of any role gets an error ("you don't have permission to view this data") rather than the full model. Without an Executive role, the only way to give Dana full access would be to put her in the security table with `All` (which the Region Manager role already does) or to make her a workspace Member (which bypasses RLS but also lets her edit, which Sam does not want).

> ✅ **Checkpoint D:** You have exactly three roles: **Region Manager**, **Store Manager**, **Executive**. Module 11 looks for these names.

## Part E: Hiding a column with object-level security (≈15 min, optional tooling)

RLS hides *rows*. Sam also wants regional managers not to see `Customers[Email]` at all. Hiding the column in Report view is cosmetic: a user with Build permission can un-hide it in Analyze in Excel. **Object-level security (OLS)** removes the table or column from the model for members of a role. Desktop cannot author OLS in the Manage roles dialog; you need **Tabular Editor** (or the TMDL view / a TMDL file in Module 11).

If Tabular Editor 2 is installed:

1. **External tools → Tabular Editor 2**. It opens connected to the model in your open Desktop file.
2. In the left tree expand **Tables → Customers** and select the **Email** column.
3. In the properties pane find **Object Level Security**. It lists each role. Set **Region Manager** to **None** (leave Executive and Store Manager at **Default**).
4. **File → Save** (Ctrl+S). Tabular Editor writes the change back to Desktop.
5. Back in Desktop, **View as → Region Manager + Other user** `catherine.king@meridianoutfitters.example`. In the **Data** pane, `Customers[Email]` is gone. Drop `Customers[Email]` into a table visual *before* starting View as and then view as the role: the visual shows an error, because the field no longer exists for that role. This is the OLS trade-off: visuals that reference a secured column break for restricted users, so report authors must design pages per audience.
6. **Stop viewing** and save.

If Tabular Editor is not installed, create the "poor man's OLS" measure instead, which masks the value rather than removing the column:

```dax
Customer Email (masked) =
VAR isExec =
    "All"
        IN CALCULATETABLE (
            VALUES ( 'Security Region Access'[Region] ),
            'Security Region Access'[Email] = USERPRINCIPALNAME ()
        )
VAR email =
    SELECTEDVALUE ( Customers[Email] )
RETURN
    IF ( isExec, email, LEFT ( email, 2 ) & "*****@" & "masked" )
```

Put `Customers[CustomerID]` and the measure in a table; view as `catherine.king@…` and then `marcus.oyelaran@…`. Masking is not security: the raw column is still in the model and still exportable by anyone with Build permission. It is a UX convenience until OLS can be applied.

> ✅ **Checkpoint E:** As Catherine King the Email field is either absent (OLS) or masked (`an*****@masked` style); as Marcus the full address shows.

## Part F: Publish, assign members, test in the service (≈15 min)

1. Delete the **Who Am I** card and measure (or hide the measure). **File → Save** as `Meridian-L2-M10.pbix`.
2. **Home → Publish**, choose the **Meridian Dev** workspace.
3. In the Power BI service open the workspace, hover the **Meridian-L2-M10** semantic model, click **More options (…) → Security**.
4. The three roles appear on the left. Select **Region Manager**. In the **Members** box type the email of a real test account in your tenant (the `@meridianoutfitters.example` addresses are fictional and will not resolve; use a colleague who is *not* a workspace member, or a test user) and click **Add → Save**.

   > In a real deployment you add a Microsoft Entra **security group** per role, not individuals, and that account's email must also be in `Security Region Access`.

5. Hover **Region Manager → More options (…) → Test as role**. The report opens with a banner *Now viewing as: Region Manager*. You will see the data filtered to **your own** email's rows in the security table, which is almost certainly none, so visuals are blank. That is correct behaviour and is itself a useful test (fail closed). Use the banner's role dropdown to switch to **Executive** and confirm everything appears.
6. Now open the report normally (not Test as role). You see **everything**. That is because you are a workspace **Admin**. RLS only applies to users with **Viewer** access or app consumers; **Admin, Member and Contributor** have edit permission on the semantic model and bypass every role. If a regional manager must be restricted, they must be a Viewer (or an app audience member), never a Member.
7. Share the report with your test account as a **Viewer** (or publish an app) and ask them to open it: they should see only the rows of the regions mapped to their email, or nothing if they are not in the security table.

> ✅ **Checkpoint F:** The semantic model's Security page lists Region Manager (with at least one member), Store Manager and Executive. Test as role → Executive shows $50,613,219.96; Test as role → Region Manager with your own account shows blank visuals unless your email is in the security table.

If you have no workspace: write down (a) which workspace role a regional manager must have, (b) where in the service role members are assigned, and (c) why "Test as role" with your own account probably shows nothing.

## Wrap-up

- Save as `Meridian-L2-M10.pbix`.
- What you built: a disconnected security table and a dynamic **Region Manager** role that handles `All`; a hierarchy **Store Manager** role that filters Employees *and* Stores (so facts follow) without bidirectional relationships; an **Executive** role that grants full access explicitly; optionally OLS on `Customers[Email]`; a published model with role members and a service-side test.
- What's next: Module 11 saves this file as a PBIP, inspects the roles in TMDL and promotes the model through a deployment pipeline where security groups are assigned per stage.

## Stretch goals

1. **Verify facts follow Stores.** Add the Module 01 measures `Target Revenue`, `Return Count` and `Refund Amount`, and Module 06's `Units On Hand`, to the test page (create `Target Revenue = SUM(Targets[TargetRevenue])` and `Return Count = COUNTROWS(Returns)` only if you rejoined without them). View as **Region Manager** / `catherine.king@…`. — *Answer:* Target Revenue = **$10,267,178.00**, Return Count = **2,356** and Units On Hand = **23,813** (pandas: SUM of `TargetRevenue`, COUNT of returns and SUM of `UnitsOnHand` at 2026-10-31 for StoreIDs with Region = West). As **Store Manager** / `heidi.lee@…`: Target Revenue = **$861,443.00**, Return Count = **191**, Refund Amount = **$40,917.62**. All four facts relate to Stores one-to-many, so a Stores filter reaches them with no extra role filter. The capstone's RLS test matrix records exactly these per-region values.
2. **Apply a sensitivity label.** In Desktop, **Home → Sensitivity** (visible only when your tenant has Microsoft Purview Information Protection enabled for Power BI) and choose **Confidential** or your organisation's equivalent. Republish. — *Answer:* the label shows in the service next to the semantic model and is inherited by the report and by any Excel export; export files carry the label's protection (encryption, if the label is configured for it). If the menu is missing, the tenant setting *Allow users to apply sensitivity labels for content* is off or you lack a Purview licence; note this in your lab notes rather than skipping it silently.
3. **Many-to-many in the security table.** Add a row `kari.anderson@meridianoutfitters.example,Central` to a copy of the CSV and refresh. — *Answer:* View as Kari now gives **$10,782,391.29** (Mountain $4,652,022.13 + Central $6,130,369.16). The `IN userRegions` pattern already supports several rows per user; a `LOOKUPVALUE`-based filter would have errored here because LOOKUPVALUE requires a single result.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| View as shows everything for every email in Region Manager | You typed the email in **Other user** but did not tick the **Region Manager** role, or the filter is on the wrong table | Tick both; confirm the filter is on **Stores** in Manage roles |
| Region Manager works in Desktop but every Viewer sees nothing in the service | Their sign-in UPN differs from the Email column (case, alias, guest `#EXT#` format) | `USERPRINCIPALNAME()` compares exact strings; fix the security table to the real UPN, or compare with `LOWER()` on both sides |
| Store Manager filters Employees but revenue is unfiltered | Only the Employees filter exists; the relationship is many-to-one *into* Stores | Add the Stores filter from Part C3 (or, less preferred, bidirectional + Apply security filter in both directions) |
| Error "a table of multiple values was supplied where a single value was expected" | `LOOKUPVALUE` found duplicate emails in Employees, or you used LOOKUPVALUE for the region lookup with multiple rows | Check for duplicate emails; use the `CALCULATETABLE ( VALUES ( ... ) )` + `IN` pattern |
| In the service you see all data even in the restricted role | Your account is Admin/Member/Contributor; RLS does not apply to you | Use **Test as role**, or test with a Viewer account |
| Tabular Editor saves but Desktop shows no change | Desktop needs a moment to re-sync the model; the changes are metadata only | Click **Refresh** on the Data pane or switch to Model view; confirm with View as |
| "Test as role" shows blank visuals | Your own email is not in `Security Region Access` | Expected (fail closed); switch the banner to Executive to confirm the model is fine |

## Answer key

All formulas used in this lab, in order:

```dax
-- Prerequisite (Module 01), calculated column on Employees
Path = PATH ( Employees[EmployeeID], Employees[ManagerID] )

-- Part A: role "West Only", table Stores (deleted at end of Part B)
[Region] = "West"

-- Part B: role "Region Manager", table Stores
VAR userRegions =
    CALCULATETABLE (
        VALUES ( 'Security Region Access'[Region] ),
        'Security Region Access'[Email] = USERPRINCIPALNAME ()
    )
RETURN
    IF ( "All" IN userRegions, TRUE (), Stores[Region] IN userRegions )

-- Part B: diagnostic measure (remove before publishing)
Who Am I = USERPRINCIPALNAME ()

-- Part C: role "Store Manager", table Employees
PATHCONTAINS (
    Employees[Path],
    LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () )
)

-- Part C: role "Store Manager", table Stores
VAR me =
    LOOKUPVALUE ( Employees[EmployeeID], Employees[Email], USERPRINCIPALNAME () )
RETURN
    Stores[StoreID]
        IN CALCULATETABLE (
            VALUES ( Employees[StoreID] ),
            FILTER ( ALL ( Employees ), PATHCONTAINS ( Employees[Path], me ) )
        )

-- Part D: role "Executive": no filters

-- Part E (fallback): masking measure
Customer Email (masked) =
VAR isExec =
    "All"
        IN CALCULATETABLE (
            VALUES ( 'Security Region Access'[Region] ),
            'Security Region Access'[Email] = USERPRINCIPALNAME ()
        )
VAR email =
    SELECTEDVALUE ( Customers[Email] )
RETURN
    IF ( isExec, email, LEFT ( email, 2 ) & "*****@" & "masked" )

-- Stretch 1 (both exist from Module 01; shown for rejoiners)
Target Revenue = SUM ( Targets[TargetRevenue] )
Return Count = COUNTROWS ( Returns )
```

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A (West Only) | $9,223,765.26 |
| B (Region Manager as luis.brown) | $8,720,854.58; as marcus.oyelaran $50,613,219.96; unknown email blank |
| B table | West $9,223,765.26 · Mountain $4,652,022.13 · Central $6,130,369.16 · East $8,720,854.58 · Online $21,886,208.83 |
| C (Store Manager as heidi.lee) | $772,687.47, 6 employees; as catherine.king $9,223,765.26; as marcus.oyelaran $50,613,219.96 |
| D | Three roles: Region Manager, Store Manager, Executive; Region Manager + Executive as luis.brown = $50,613,219.96 |
| E | Email absent (OLS) or masked for catherine.king; full for marcus.oyelaran |
| F | Security page lists three roles; Test as role → Executive $50,613,219.96 |
| Stretch 1 | West: Target $10,267,178.00, Returns 2,356, Units On Hand 23,813 · S001: Target $861,443.00, Returns 191, Refunds $40,917.62 |
| Stretch 3 | Kari with Mountain + Central = $10,782,391.29 |
