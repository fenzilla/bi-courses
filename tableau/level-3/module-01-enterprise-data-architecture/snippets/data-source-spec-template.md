# Data source spec: <name as published>

One page. Fill every section; write "none" rather than leaving a heading empty. Keep this file next to the published asset's description (paste the first three sections into the site description if they fit).

## 1. Identity

| | |
|---|---|
| Published name | `Meridian Sales (Certified)` |
| Project | `Meridian Analytics / Prod` |
| Owner (name, email) | |
| Backup owner | |
| Certified by / date | |
| Current revision | (site → data source → … → Revision History) |
| Connects to | (files / database / virtual connection; name them) |
| Downstream (from Lineage) | n workbooks, n sheets, owners: |

## 2. What it answers and what it does not

- Questions this source is for:
- Questions to take elsewhere (and where):

## 3. Grain and tables

| Logical table | Grain (one row =) | Rows | Related to | On |
|---|---|---|---|---|
| Sales | one order line | 169,502 | Products, Stores, Customers, Dates | Product ID, Store ID, Customer ID, Order Date = Date |
| | | | | |

Semi-additive or different-grain facts and how to use them safely:

## 4. Refresh

| | |
|---|---|
| Connection type | Extract (Logical Tables) |
| Refresh type | Incremental; new rows identified by `Order Date` on `Sales`; full refresh on the first Sunday of each month |
| Schedule and window | |
| Runs via | (Cloud direct / Bridge pool name / manual from Desktop) |
| Last verified refresh | date, rows before → after |
| Failure notifications go to | |

## 5. Fields

| Folder | Fields exposed | Hidden technical fields |
|---|---|---|
| Keys | | |
| Dates | | |
| Money | | |
| Geography | | |
| Returns | | |
| Targets | | |

Default properties set (format, aggregation): 

Calculated fields shipped with the source (name → formula, one line each):

## 6. Security

| | |
|---|---|
| Enforcement point | (data policy on virtual connection / data source filter) |
| Rule | |
| Entitlement table and owner | |
| Test evidence | user → expected → observed, for 5 regional managers + 2 All users |

## 7. Certification criteria met

- [ ] Row count and revenue match REFERENCE_NUMBERS (169,502; $50,613,219.96)
- [ ] Business names; comments on the 15 key fields; folders; technical fields hidden; defaults set
- [ ] Description on the site; owner is a current employee
- [ ] Security tested as 7 users
- [ ] Refresh scheduled (or documented why not) and verified
- [ ] This spec is complete and linked from the description

## 8. Known issues and deprecation

| Issue | Impact | Workaround | Owner | Target fix |
|---|---|---|---|---|
| | | | | |

Replacement / deprecation plan (if any):

## 9. Change log

| Revision | Date | Change | By |
|---|---|---|---|
| 1 | | Initial certified publish | |
| 2 | | | |
