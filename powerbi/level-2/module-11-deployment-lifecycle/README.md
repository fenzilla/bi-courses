# Module 11: Deployment and lifecycle management

**Course:** Power BI · Level 2 (Analyst) · Module 11 of 12
**Estimated time:** 60–70 min lecture + 90 min lab (Parts A–B ≈ 35 min offline; Parts C–F ≈ 55 min with a Fabric workspace)

## Learning objectives

By the end of this module you will be able to:

1. **Save** a Power BI report as a Power BI Project (`.pbip`), **navigate** its folder structure and **read and edit** a measure definition in TMDL.
2. **Use** Git to initialise a repository, commit, branch and diff a Power BI Project, keeping data caches out of source control.
3. **Connect** a Fabric workspace to a Git repository, **commit** workspace items and **explain** the branch-per-workspace pattern.
4. **Build** a Dev/Test/Prod deployment pipeline, **deploy** between stages, **compare** stages and **configure** a deployment rule on the `DataFolder` parameter.
5. **Publish** a shared semantic model, **create** a thin report over a live connection, **endorse** the model (Promoted/Certified) and **use** lineage view and impact analysis before a change.
6. **Configure** refresh schedules, failure notifications and read refresh history; **describe** what the XMLA endpoint unlocks and on which licences it is available.

## Prerequisites

- Modules 1–10 of this level, in particular: the `RangeStart` and `RangeEnd` parameters (Module 2) and the `DataFolder` parameter (Level 1 Module 04; the starter file does not have it, and the lab's Rejoining section shows how to add it in two minutes), the `Returns` table and `Refund Amount` measure (Module 1), and publishing with RLS roles (Module 10).
- `Meridian-L2-M10.pbix` (or rejoin instructions in `lab.md`).
- Power BI Desktop (2026 monthly release), Git for Windows, a text editor.
- For lab Parts C–F: a workspace on a Fabric trial, Fabric/Premium capacity or Premium Per User. Every one of those parts has an offline alternative.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 38 spec slides → 42 rendered (4 quizzes). Build: `node tools/build_deck.js powerbi/level-2/module-11-deployment-lifecycle/deck.json` |
| `module-11-deployment-lifecycle-slides.pptx` | Rendered deck (the speaker notes are the lecture) |
| `lab.md` | Lab 11: Parts A–F plus stretch goals, troubleshooting and answer key |
| `quiz.md` | 12-question knowledge check, 4 marked [PL-300] |
| `snippets/net_revenue.dax` | The `Net Revenue` measure |
| `snippets/total_revenue_description.tmdl` | The TMDL lines for Part A (and the TMDL form of `Net Revenue`) |
| `snippets/gitignore.txt` | Contents for the repo-root `.gitignore` |
| `snippets/measure_dictionary.py` | Offline stretch: TMDL → Markdown measure dictionary |
| `snippets/measure_dictionary_tabular_editor.csx` | Stretch: same dictionary from Tabular Editor 2 over XMLA |
| `snippets/list_workspaces.ps1` | Stretch: list workspaces and last refresh with `MicrosoftPowerBIMgmt` |

A `deck.pptx`, where present, is an earlier render of the same deck and can be deleted.

## How it fits the Meridian story

Sam Kowalczyk (IT / Data Platform lead) needs the Meridian model to pass an audit before the capstone goes live: source control, a Dev/Test/Prod path, and a certified model that Lena (Finance) and Tomás (Merchandising) build on rather than copying the pbix. Along the way Tomás gets the `Net Revenue` measure he asked for (`[Total Revenue] - [Refund Amount]` = $50,613,219.96 − $2,828,135.51 = **$47,785,084.45**; Module 1 built `Refund Amount` and left this one for today so that the branch has a real change to carry), delivered on a feature branch through a pull request and the pipeline. Module 12, the capstone, requires this packaging: a PBIP in Git with at least five commits and a Dev → Test pipeline with the `DataFolder` rule (endorsement and a thin report are good practice there, not graded items).

## Deliverable

`Meridian-L2-M11.pbip` (a folder with `Meridian-L2-M11.Report/` and `Meridian-L2-M11.SemanticModel/`) in a Git repository with at least three commits, plus (Fabric) the `Meridian Analytics` deployment pipeline showing *Same* across all stages and the thin report `Meridian Exec (thin)` in Prod.

## Notes on product UI

Fabric's portal changes monthly. The lab describes *where* a control lives (for example "the Test stage's semantic model → deployment rules", "Workspace settings → Git integration") rather than relying on exact button labels. PBIP, TMDL and PBIR have moved from preview toward default over several releases: if an option is missing from **Options → Preview features**, it is already on. XMLA, deployment pipelines and Git integration require capacity (Fabric trial is enough); Pro workspaces on shared capacity do not have them.
