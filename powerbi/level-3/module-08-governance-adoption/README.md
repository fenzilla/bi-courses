# Module 08: Governance and adoption

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 08 of 10
**Estimated time:** 60–70 min lecture + 90 min lab (Parts A, B, D, E, F ≈ 70 min fully offline; Part C ≈ 20 min in the Dev workspace, with an offline alternative)
**Previous:** Module 07 Automation, APIs and embedding (`Meridian-L3-M07-scripts/`, incl. `inventory.json`) · **Next:** Module 09 Copilot and AI in Power BI (opens `Meridian-L3-M05.pbip` as republished in this lab's Part C, and `governance/Meridian-BI-Standards.md`)

## Why this module exists

Meridian now has a shared enterprise model, Fabric capacity, automated refresh and export, and forty people who want to build on it. Sam Kowalczyk (IT / Data Platform lead) has asked for a governance audit before the capstone goes live. This module teaches governance as an enabling practice: the tenant settings that decide what is possible, the trust signals consumers rely on (endorsement, lineage, catalog), the logs operators rely on (activity events, admin scan, Purview audit), the written standards a team can apply without calling the analytics team, and the people loop (a Center of Excellence) and cost model that keep it alive.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** what governance is for using the Fabric adoption roadmap, and **classify** content by ownership model (business-led, managed self-service, enterprise) and delivery scope (personal, team, departmental, enterprise) to decide how much governance it needs.
2. **Review** the Fabric admin portal's tenant settings against a 25-item checklist, **state** the recommended value and rationale for the settings that matter most (export, publish to web, external sharing, certification, sensitivity labels, service principals, workspace creation, Copilot, custom and script visuals), and **read** capacity consumption and throttling in the Capacity Metrics app.
3. **Apply** endorsement (Promoted; Certified where authorised), descriptions and a sensitivity label, and **use** lineage view, impact analysis and the OneLake catalog to assess the blast radius of a change.
4. **Produce** usage and audit findings from the activity events API and the admin scan API (top reports, inactive users, exports, publish to web, duplicate semantic models, unendorsed reports, individually owned models) with the module's Python scripts, offline or live.
5. **Write** a one-page BI standards document covering naming, folders, theme, measure dictionary rule, a certification checklist, a performance budget and a review process, and **define** deployment pipeline rules, an approval step and workspace roles for a team.
6. **Describe** Center of Excellence patterns (hub-and-spoke, champions, office hours, intake), information protection and DLP, data residency, and the cost shape of Pro, PPU and Fabric F SKUs with pause/resume and chargeback.

## Prerequisites

- Level 3 Modules 1–7, in particular: the shared enterprise model and workspace topology (Module 1), capacity units (Module 2), Tabular Editor descriptions and BPA (Module 5), the REST API token and admin scan from Module 7.
- Level 2 Module 11 (PBIP, TMDL descriptions, deployment pipelines, endorsement, lineage) and Module 10 (RLS, sensitivity labels, workspace roles).
- Python 3.10+ (standard library only). Power BI Desktop. A workspace named *Meridian Analytics (Dev)* holding *Meridian Enterprise Model* and the report *Meridian Executive* (Module 05 Part H), plus `Meridian-L3-M05.pbip`, for lab Part C (rejoining steps in `lab.md`). The Fabric administrator role is **not** required: tenant settings are reviewed from a checklist, hypothetically if needed.

## Files

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec: 36 spec slides → 40 rendered (4 quizzes). Build: `node tools/build_deck.js powerbi/level-3/module-08-governance-adoption/deck.json` |
| `module-08-governance-adoption-slides.pptx` | Rendered deck (build: `node tools/build_all.js powerbi/level-3`) |
| `lab.md` | Lab 08: Parts A–F, stretch goals, troubleshooting, answer key with sample-data numbers |
| `quiz.md` | 12-question knowledge check, 3 marked [PL-300] / [DP-600] |
| `snippets/activity_report.py` | Activity events → Markdown findings (top reports, inactive users, exports, shares, publish to web). `--dry-run` reads the sample; live mode calls the admin API one day at a time |
| `snippets/lineage_map.py` | Admin scan result → Mermaid lineage map + three finding tables; `--impact` gives an offline impact analysis for one model |
| `snippets/sample_activity.json` | 198 synthetic activity events, 2026-10-20 to 2026-11-18, in the API's `activityEventEntities` shape |
| `snippets/sample_users.csv` | 22-user roster (UPN, name, department, licence) for the inactive-user check |
| `snippets/sample_scan.json` | Synthetic admin scan of 6 Meridian workspaces, 7 semantic models, 16 reports, 10 data sources, with users and endorsement |
| `snippets/Meridian-BI-Standards-template.md` | Template for the standards document (Part D) |
| `snippets/tenant_settings_checklist.md` | 25 tenant settings with defaults, recommended values and rationale (Part F) |

Snippet extensions outside the authoring guide's list: `.md` templates and `.csv` (the user roster); the `.py` scripts use only the standard library.

Data used: the lab does not load the Meridian CSVs; it audits the estate built from them. Reference numbers quoted in descriptions come from `shared-data/REFERENCE_NUMBERS.md` (`Total Revenue` $50,613,219.96; `Net Revenue` $47,785,084.45). All sample-data checkpoint numbers (event counts, duplicates, endorsement counts) were produced by running the two scripts over the shipped sample files and are listed in the lab's answer key.

## How it fits the Meridian story

The audit finds what any growing BI estate finds: Lena has a copy of the Sales data in a Finance sandbox, Marcus's team points a second model straight at the production folder, Tomás shares a personal-workspace report with a Gmail address and publishes it to the web, four Pro licences are idle, and most reports carry no endorsement. The student turns this into a lineage map, findings with actions, endorsements and a label on the enterprise model, a standards document the whole team can apply, pipeline rules with an approval step, a roles table and a tenant settings review for Sam. Module 9 then prepares the same model for Copilot, which depends on the descriptions, endorsement, labels and tenant settings decided here, and the capstone requires the standards document as a deliverable.

## Deliverable

`governance/` containing `activity_findings.md`, `lineage_map.md`, `endorsement_log.md`, `Meridian-BI-Standards.md`, `pipeline_and_roles.md`, `tenant_settings_review.md` and a `README.md` index.

## Notes on product UI and honesty

- Tenant setting labels are quoted as the Fabric admin portal shows them in 2026; Microsoft renames settings and the lab tells students to use the page's search box. The *Default* column in the checklist reflects documented defaults and should be verified against the tenant.
- Fabric deployment pipelines have no native approval gate; the module says so and teaches approval as permissions plus a recorded sign-off (optionally enforced from Azure DevOps via the REST API).
- Prices on the cost slide are 2026 US list prices to teach the shape of the decision, with an explicit caveat to confirm current pricing.
- Certification is normally greyed out for student accounts; the lab treats recording the request as the correct outcome, not a failure. Sensitivity labels require Purview labels enabled for Fabric; the lab names the controlling setting when the button is missing.
