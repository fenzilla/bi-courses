# Module 03: Incremental refresh and advanced Power Query

**Course:** Power BI · Level 3 · Module 03
**Estimated time:** 60–70 min lecture + 90 min lab
**Stakeholder:** Sam Kowalczyk, IT / Data Platform lead

## Where this fits in the Meridian story

Level 2 Module 2 taught `RangeStart`/`RangeEnd` and the half-open filter and left the policy switched off; the Level 3 starter and Module 1 do not carry those parameters, so this lab creates them first. Level 3 Modules 1 and 2 built the enterprise architecture (composite model, Fabric lakehouse, Direct Lake). This lab reopens `Meridian-L3-M01.pbip`, the Import star with the web-sessions tables, because Module 2's project is a live connection to a Direct Lake model and has no Power Query of its own. Sam's problem now is operational: the nightly refresh reloads 169,502 Sales rows that have not changed and the business expects ten times the volume. In this module you move Sales to `meridian.db` over ODBC so the date filter folds, switch on a policy of 5 years archive / 1 month refresh with detect data changes on `ShipDate`, publish, and look at the partitions the service creates through the XMLA endpoint with Tabular Editor 2. You then practise the bootstrap technique (apply the refresh policy without data, load one partition by TMSL), write `fnGetPages`, a `List.Generate` paging function with schema-drift handling in both its local-file and `Web.Contents` forms, read a recursive function with `@`, and dry-run an enhanced refresh PowerShell script. Module 4 opens the result, `Meridian-L3-M03.pbip`, for advanced DAX patterns.

## Learning objectives

By the end of this module you can:

1. **Configure** incremental refresh end to end: `RangeStart`/`RangeEnd`, a folding half-open filter, the archive and refresh windows, detect data changes, complete periods, and the real-time DirectQuery option, and **state** which of these are capacity-gated.
2. **Verify** query folding of the range filter with View Native Query and **explain** why non-folding sources (CSV, Excel, most APIs) make incremental refresh slower rather than faster.
3. **Describe** how the service creates, merges and expires partitions, **list** them over the XMLA endpoint, and **bootstrap** a large table by applying the refresh policy and refreshing partitions individually with TMSL or the enhanced refresh API.
4. **Compare** hybrid tables, dataflow (Gen1/Gen2) incremental refresh and custom connectors (Power Query SDK) and **decide** when each is worth its license or operational cost.
5. **Write** advanced M: recursion with `@`, typed generic functions, `Table.Combine` with `Table.SelectColumns(..., MissingField.UseNull)` for schema drift, `Web.Contents` with `RelativePath`/`Query` for refreshable API calls, and a `List.Generate` paging loop over `Json.Document` results.
6. **Orchestrate** refresh: trigger specific partitions with the enhanced refresh REST API from PowerShell, poll status, chain refresh after a Fabric pipeline load with retries and failure notifications, and **tune** gateway clusters, `StreamBeforeRequestCompletes`, parallel loading and `Table.Buffer` with their caveats.

## Prerequisites

- Level 2 complete, in particular Module 2 (Power Query advanced: M syntax, functions, folding, `RangeStart`/`RangeEnd`); Level 3 Module 1 complete with `Meridian-L3-M01.pbip` saved (the Import star; the lab explains how to rejoin from the starter). Module 2's Fabric items are not needed.
- Power BI Desktop, latest monthly release, saving in PBIP format.
- The 64-bit SQLite3 ODBC driver for Part A (`Sales` is loaded in **Import** mode over ODBC, which the built-in connector supports; Module 1 explained that ODBC cannot do DirectQuery); an on-premises data gateway on your machine with the same driver for the service refresh in Part B.
- A Fabric trial / Premium / PPU workspace for the XMLA endpoint (Parts B–C, F). A Pro workspace runs incremental refresh but cannot show partitions; the lab provides the fallback at each step.
- Tabular Editor 2 (free); optionally SQL Server Management Studio and DAX Studio; PowerShell with the `MicrosoftPowerBIMgmt` module (Part F can be dry-run without it).

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 34 slide objects, 38 rendered slides (4 quizzes, 5 sections). Render with `node tools/build_deck.js powerbi/level-3/module-03-incremental-refresh-advanced-m/deck.json` |
| `module-03-incremental-refresh-advanced-m-slides.pptx` | Rendered deck |
| `lab.md` | Lab 3: Parts A–F, three stretch goals, checkpoints, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check (2 PL-300-style, 2 DP-600-style) with answer key |
| `snippets/PartA_Sales_ODBC.m` | The whole Sales query over ODBC with the folding `FilterRange` step |
| `snippets/PartC_ApplyRefreshPolicy.cs.txt` | Tabular Editor 2 C# one-liner equivalent of Apply Refresh Policy |
| `snippets/PartC_RefreshPartition2022.json`, `PartC_RefreshWithEffectiveDate.json` | TMSL refresh commands for SSMS |
| `snippets/PartD_fnGetPages_local.m`, `PartD_fnGetPages_web.m`, `PartD_StoreEvents.m` | The paging function over local files, its `Web.Contents` twin, and the calling query |
| `snippets/PartE_Recursion.m` | Factorial and month-list recursion with `@`, plus the `List.Generate` equivalent |
| `snippets/PartF_EnhancedRefresh.ps1` | Enhanced refresh of named partitions with polling; `$DryRun` switch |
| `snippets/api_sim/page_1.json` … `page_5.json` | Simulated paged API: 100 Meridian store events, with schema drift on pages 4 and 5 |

Snippet extensions outside the authoring guide's list: `.cs.txt` (a Tabular Editor C# one-liner, saved as text so it is not mistaken for a compilable file), `.ps1` (PowerShell) and the `api_sim/*.json` pages.

## Data used

| Path | Rows | Role |
|---|---|---|
| `shared-data/data/database/meridian.db`, table `Sales` | 169,502 | Incremental refresh source (ODBC, Import mode); dates stored as ISO text |
| `snippets/api_sim/page_*.json` | 5 × 20 | Paged JSON API simulation for `fnGetPages` |

Key numbers quoted in the lab (from `REFERENCE_NUMBERS.md` and the database): Sales lines per year 2022 **27,933** · 2023 **31,924** · 2024 **35,749** · 2025 **39,694** · 2026 **34,202**; 2026 by quarter Q1 **7,078** · Q2 **11,385** · Q3 **12,538** · October **3,201** · November **0**; 2022 revenue **$8,207,620.96**; 143 October 2026 orders shipped in November (max `ShipDate` 2026-11-07). Partition names follow Power BI's Year / YearQn / YearQnMM scheme (`2022`, `2026Q1`, `2026Q410`, `2026Q411`) and depend on the refresh date; Module 7 and the capstone use the same scheme. Store events: **100** rows, **5,431** attendees (20 nulls from page 4), cost **$147,455.11**, Trail Cleanup **20** events.

## Deliverable

`Meridian-L3-M03.pbip` (saved from `Meridian-L3-M01.pbip`, so the Module 1 web tables are still present): `Sales` sourced from `Odbc.DataSource` on `meridian.db` with a folding `FilterRange` step and an incremental refresh policy (5 years / 1 month, detect data changes on `ShipDate`); `fnGetPages` and `fnGetPagesWeb` function queries; `StoreEvents` loaded (100 rows); `Recursion_Demo` load-disabled; `RangeStart`/`RangeEnd` intact; `Total Revenue` still $50,613,219.96. Published copy refreshed in the service with partitions verified (capacity) or row counts verified (Pro).
