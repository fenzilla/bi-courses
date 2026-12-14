# Tenant settings checklist (Lab 8 Part F)

Open **Fabric admin portal → Tenant settings** (settings gear → Admin portal; you need the Fabric administrator role, or ask the instructor to screen-share). Each setting below has three possible states: *Enabled for the entire organization*, *Enabled for specific security groups* (optionally *except* some groups), or *Disabled*. Setting labels are quoted as the portal shows them in 2026; Microsoft renames settings occasionally, so use the page's search box if a label has moved.

Fill the **Course tenant value** column from what you see (or write "hypothetical" and assume Microsoft's defaults, which are given in the Default column) and mark **Compliant** Yes/No against the Meridian recommendation. Copy this file to `governance/tenant_settings_review.md` before editing.

| # | Section | Setting | Default | Meridian recommended value | Rationale | Course tenant value | Compliant? |
|--:|---|---|---|---|---|---|---|
| 1 | Workspace settings | Users can create workspaces | Enabled, entire org | Specific group `MER-BI-Authors` | Every workspace is a governance surface; sprawl is the first symptom of no governance | | |
| 2 | Workspace settings | Block users from reassigning personal workspaces (My workspace) | Disabled | Enabled | Personal workspaces must stay personal; production content lives in team workspaces | | |
| 3 | Workspace settings | Users can create Fabric items | Enabled (on Fabric capacity) | Specific group `MER-BI-Authors` | Lakehouses and notebooks consume capacity units; restrict to trained builders | | |
| 4 | Export and sharing | Publish to web | Enabled for specific users, "allow existing codes" varies | Disabled (if an exception is unavoidable: specific group + *Only allow existing codes*) | Publish to web is anonymous public internet access with no RLS and no label protection | | |
| 5 | Export and sharing | Export to Excel | Enabled, entire org | Enabled, entire org | Blocking it drives people to screenshots; sensitivity labels travel with the file | | |
| 6 | Export and sharing | Export to .csv | Enabled, entire org | Specific group `MER-BI-Analysts` | CSV carries no label or protection; analysts need it, viewers do not | | |
| 7 | Export and sharing | Download reports | Enabled, entire org | Specific group `MER-BI-Authors` | A downloaded .pbix contains the whole model and bypasses RLS | | |
| 8 | Export and sharing | Export reports as PowerPoint presentations or PDF documents | Enabled, entire org | Enabled, entire org | Low risk; labels and watermarks apply | | |
| 9 | Export and sharing | Users can invite guest users to collaborate through item sharing and permissions | Enabled, entire org | Disabled (exceptions via `MER-BI-ExternalSharing`) | External sharing should be a decision, not a click | | |
| 10 | Export and sharing | Guest users can access Microsoft Fabric | Enabled, entire org | Specific group of approved B2B guests | Guests in the directory should not automatically reach BI content | | |
| 11 | Export and sharing | Allow specific users to turn on external data sharing | Disabled | Disabled | OneLake external data sharing exposes raw tables across tenants | | |
| 12 | Export and sharing | Certification | Disabled | Enabled for `MER-BI-Certifiers` with the Standards doc URL as the certification process link | Certified means reviewed; only reviewers may certify | | |
| 13 | Information protection | Allow users to apply sensitivity labels for content | Disabled | Enabled, entire org | Labels are the mechanism that protects exports; nothing else travels with the data | | |
| 14 | Information protection | Apply sensitivity labels from data sources to their data in Power BI | Disabled | Enabled | Labels on the source (SQL, lakehouse) flow to the model automatically | | |
| 15 | Information protection | Automatically apply sensitivity labels to downstream content | Disabled | Enabled | A Confidential model should produce Confidential reports without asking authors | | |
| 16 | Information protection | Restrict content with protected labels from being shared via link with everyone in your organization | Disabled | Enabled | "People in your organization" links defeat the purpose of a Highly Confidential label | | |
| 17 | Developer settings | Service principals can use Fabric APIs | Disabled | Specific group `MER-BI-SPNs` | Automation (Module 7) must run as a service principal, but not any app registration | | |
| 18 | Admin API settings | Service principals can access read-only admin APIs | Disabled | Specific group `MER-BI-SPNs` | The nightly admin scan and activity extraction run unattended | | |
| 19 | Admin API settings | Enhance admin APIs responses with detailed metadata (and the companion DAX and mashup expressions setting) | Disabled | Enabled | Without it the scan result has no tables, columns, measures or source expressions, so lineage is blind | | |
| 20 | Copilot and Azure OpenAI | Users can use Copilot and other features powered by Azure OpenAI | Enabled, entire org | Specific group `MER-BI-CopilotPilot` until Module 9's readiness checklist passes | Copilot answers are only as good as model descriptions; pilot first | | |
| 21 | Copilot and Azure OpenAI | Data sent to Azure OpenAI can be processed outside your capacity's geographic region, compliance boundary, or national cloud instance | Disabled | Disabled unless Legal approves | Data residency commitment | | |
| 22 | Power BI visuals | Allow visuals created using the Power BI SDK, and Add and use certified visuals only | Enabled / Disabled | Enabled / **Enabled** (plus an allow-list in Organizational visuals) | Uncertified visuals can call external services with your data | | |
| 23 | R and Python visuals | Interact with and share R and Python visuals | Enabled, entire org | Disabled (exception group `MER-BI-DataScience`) | Script visuals run code and send data to the script host; also unsupported in several embed scenarios | | |
| 24 | Audit and usage | Usage metrics for content creators, and Per-user data in usage metrics for content creators | Enabled / Enabled | Enabled / Enabled, after a privacy review with HR | Authors need to know who uses what; per-user data is personal data under most privacy laws | | |
| 25 | Git integration | Users can synchronize workspace items with their Git repositories | Enabled (where available) | Specific group `MER-BI-Authors` | Source control is required for Dev workspaces, and only trained authors should connect repositories | | |

## Scoring

- Count the **Compliant = No** rows. Each one is a finding in your audit report.
- Mark the three you would fix first and say why (risk × ease). For Meridian the usual order is: Publish to web (4), Certification (12), sensitivity labels (13 to 16).
- Record who owns each change: tenant settings are owned by the Fabric administrator (Sam Kowalczyk), not by the analytics team.
