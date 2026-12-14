# Module 10: Security

**Course:** Power BI · Level 2 (Analyst) · Module 10 of 12
**Estimated time:** 60–70 minutes lecture + 80–90 minutes lab
**Previous:** Module 09 Performance tuning (`Meridian-L2-M09.pbix`) · **Next:** Module 11 Deployment and lifecycle management (opens `Meridian-L2-M10.pbix`)

## Why this module exists

Meridian is about to publish the analytics model to the whole retail organisation. Sam Kowalczyk (IT / Data Platform lead) has one condition: a regional manager must see only their region, a store manager only their store, and the executives everything. Nobody should be able to work around that by exporting to Excel or by being a workspace member "for convenience". This module teaches how Power BI enforces that, and, just as importantly, where it does not.

## Learning objectives

After this module you can:

1. **Describe** the six security layers of a Power BI / Fabric solution (tenant and workspace roles, app audiences and sharing, row-level security, object-level security, sensitivity labels and DLP, data source credentials) and state which layer solves a given requirement.
2. **Create** static and dynamic row-level security (RLS) roles in Power BI Desktop, including a dynamic role driven by `USERPRINCIPALNAME()` and a disconnected security table that supports an "All" value.
3. **Implement** hierarchy-based RLS with `PATH` / `PATHCONTAINS` on the Employees table and **explain** why a filter on Employees does not reach Stores and Sales unless you filter Stores directly or apply the security filter in both directions.
4. **Test** roles with **View as** (role and "Other user") in Desktop and **Test as role** in the Power BI service, and **assign** users and groups to roles after publishing.
5. **Distinguish** RLS from workspace roles, object-level security (OLS), column masking and sensitivity labels, and **list** what RLS does not protect (the .pbix file, Admin/Member/Contributor workspace roles) and what it does (export, Analyze in Excel, apps).
6. **Evaluate** the performance and audit implications of RLS filters that run inside every query.

## Prerequisites

- Modules 01–09 of this level; in particular the Employees `Path` calculated column from Module 01, the multi-fact model (Sales, Returns, Targets, Inventory related to Stores) and the measures `Total Revenue`, `Target Revenue`, `Return Count`, `Refund Amount` (Module 01) and `Units On Hand` (Module 06), which the role tests read.
- A Fabric trial, Pro or PPU workspace for Part F (publishing). Everything else works offline in Desktop.
- Optional: Tabular Editor 2 (free) for the object-level security exercise in Part E.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (38 slide objects, 43 rendered; 5 quizzes). Render with `node tools/build_deck.js powerbi/level-2/module-10-security/deck.json` |
| `module-10-security-slides.pptx` | Rendered deck (the speaker notes are the lecture) |
| `lab.md` | Lab 10: static, dynamic and hierarchy RLS, Executive role, OLS, publishing (Parts A–F) |
| `quiz.md` | 12-question knowledge check, 5 marked [PL-300] |
| `snippets/rls.dax` | Every role filter expression and helper measure used in the lab |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

Data used: `shared-data/data/L2-analyst/security_region_access.csv` (7 rows: Email → Region, with `All` for the VP and CEO) and `employees.csv` (255 rows, self-referencing ManagerID). Reference numbers come from `shared-data/REFERENCE_NUMBERS.md`; store-level values used in Part C were computed from `sales_all.csv` with pandas (SUM of LineTotal per StoreID) and the method is stated in the lab.

## How it fits the Meridian story

Sam needs the model locked down before Module 11 moves it through Dev → Test → Prod. The roles you create here ("Region Manager", "Store Manager", "Executive") and the disconnected `Security Region Access` table are carried forward under exactly these names: Module 11 saves them into TMDL and the Level 2 capstone grades them (dynamic RLS with an eight-user View-as test matrix). Lab deliverable: `Meridian-L2-M10.pbix`.
