# Meridian BI Standards

**Owner:** Analytics Center of Excellence (`<your name>`, Sam Kowalczyk) · **Version:** 0.1 draft · **Review cadence:** quarterly
**Applies to:** every semantic model and report in a `Meridian … (Prod)` workspace, and everything that asks for Promoted or Certified endorsement.

> Replace every `<placeholder>`. Delete this line. Keep the whole document to one or two pages; a standard nobody reads is not a standard.

## 1. Purpose and scope

<Two or three sentences: why these standards exist (trust, reuse, speed), what they cover, what they deliberately leave alone (personal exploration in My workspace).>

## 2. Naming conventions

| Object | Pattern | Example | Anti-example |
|---|---|---|---|
| Workspace | `Meridian <Domain> (<Stage>)`, stage in Dev / Test / Prod | `Meridian Analytics (Prod)` | `Marcus test ws2` |
| Semantic model | `Meridian <Subject> Model` | `Meridian Enterprise Model` | `Meridian-L3-M05 (2)` |
| Report | `<Audience or subject> <Noun>`; no author name, no version number | `Store Performance` | `Sales v2 (Tomás)` |
| Measure | Title Case, business words, unit or % suffix when ambiguous, no `Sum of`, no table prefix | `Revenue YoY %` | `sum_LineTotal2` |
| Column | Title Case with spaces for visible columns; keys and technical columns hidden | `Order Date` | `OrderDate_fk` |
| Calculation group / item | Noun for the group, short label for items | `Time Calculations` / `YTD` | `CG1` / `calc item 3` |
| Git branch | `feature/<ticket>-<short-slug>` | `feature/412-net-revenue` | `tomas-branch` |

<Add your own rows if the team uses dataflows, lakehouses or paginated reports.>

## 3. Folder structure

**Repository (PBIP in Git):**
```
meridian-analytics/
  <fill in: where models, reports, scripts and docs live>
```

**Display folders in the model** (every measure must be in exactly one):
- `<folder 1, e.g. Revenue>`
- `<folder 2, e.g. Margin>`
- `<…>`

## 4. Theme and visual standards

- Theme file: `<path to Meridian theme JSON>`; every Prod report uses it (**View → Themes → Browse for themes**).
- Colours: `<brand palette>`; red/green only with a second cue (icon or label).
- Fonts: `<font>`; minimum 10 pt in tables, 12 pt elsewhere.
- Accessibility: alt text on every non-decorative visual, tab order set, contrast ≥ 4.5:1, no information conveyed by colour alone.
- Page: one question per page, a title that states it, a last-refresh timestamp on the first page.

## 5. Measure dictionary rule

Every measure has a **description** in the model (TMDL `description:` line, or Model view → Properties) that says, in one sentence, what it means in business terms and how it is calculated, with the grand-total reference value where one exists.

Example: `Total Revenue — Revenue = SUM of Sales[LineTotal]. Grand total $50,613,219.96 (2022-01-01 to 2026-10-31).`

The measure dictionary (`MEASURES.md`) is generated from TMDL by `measure_dictionary.py` (Level 2 Module 11) on every release; it is never hand-edited.

## 6. Certification checklist

A semantic model (or report) may be **Certified** only when a reviewer from `MER-BI-Certifiers` ticks every item. Promoted requires items 1–5 and the author's own sign-off.

| # | Criterion | How to check |
|--:|---|---|
| 1 | Star schema: facts and dimensions, no snowflakes beyond one level, no bidirectional filters without a written reason | Model view |
| 2 | Lives in a Prod workspace on capacity, deployed through the pipeline (not published from Desktop) | Pipeline history |
| 3 | Owned by a service principal or group account, not a person | Settings → semantic model owner / configuredBy |
| 4 | Every visible measure has a description and a display folder | BPA rule or `measure_dictionary.py` |
| 5 | Naming conventions in section 2 are met | BPA rules |
| 6 | Best Practice Analyzer (Microsoft rule set) shows zero errors | Tabular Editor |
| 7 | Reference numbers match `REFERENCE_NUMBERS.md` (`Total Revenue` = $50,613,219.96; `Net Revenue` = $47,785,084.45) | Card visuals |
| 8 | RLS roles tested with **Test as role** for at least one user per role | Service |
| 9 | Sensitivity label applied and inherited by downstream reports | Lineage view |
| 10 | Refresh scheduled, failure notifications to the CoE mailbox, last 7 refreshes succeeded | Refresh history |
| 11 | Performance budget (section 7) met on the busiest page | Performance analyzer / DAX Studio |
| 12 | Documentation page or README links to this standard and the measure dictionary | Report |
| <13> | <your criterion> | <how> |

## 7. Performance budget

| Metric | Budget | Measured with |
|---|---|---|
| Visuals per page | ≤ `<n>` | Count |
| Slowest visual, warm cache | ≤ `<n>` ms | Performance analyzer |
| Slowest DAX query | ≤ `<n>` ms storage engine, ≤ `<n>` ms total | DAX Studio server timings |
| Model size (Import) | ≤ `<n>` MB; no column above `<n>` MB without a reason | VertiPaq Analyzer |
| Scheduled refresh duration | ≤ `<n>` min | Refresh history |
| Capacity: model's share of CU in the metrics app | ≤ `<n>` % of daily CU | Capacity Metrics app |

## 8. Review process

1. Author opens a pull request (feature branch → `main`) with the PBIP diff and a filled checklist.
2. <Who> reviews within <n> working days using sections 2–7.
3. Merge triggers deployment to Test; <who> runs the reference-number checks.
4. Release manager deploys Test → Prod on <cadence>; the approval record is <where>.
5. Endorsement is applied only after step 4. Certification requests go to `<mailbox or Teams channel>`.
6. Exceptions: <how to ask, who decides, how long an exception lasts>.

## 9. Ownership and roles

| Role | Who | Responsibility |
|---|---|---|
| Executive sponsor | Dana Whitfield | Funds the CoE, breaks ties |
| Fabric administrator | Sam Kowalczyk | Tenant settings, capacities, domains |
| Data steward (Sales domain) | <name> | Certifies models, owns definitions |
| CoE lead | <name> | Standards, office hours, champions network |
| Domain champions | <names> | First-line help in each department |
