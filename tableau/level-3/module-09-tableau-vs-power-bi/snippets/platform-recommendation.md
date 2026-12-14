# Memo: BI platform strategy for Meridian Outfitters (model answer, Lab 09 Part D)

**To:** Dana Whitfield (CEO), Lena Okafor (Finance Controller), Sam Kowalczyk (IT / Data Platform)
**From:** Analytics team
**Length:** one page. Prices are deliberately not quoted; the shapes below are from the vendor pricing pages, to be re-checked on the date of decision.

## Context and assumptions

Meridian has 39 stores plus the website, 255 employees, a six-person analytics team fluent in Tableau, and about **60 regular report viewers** today (39 store managers, 5 regional managers, executives and HQ). Over 2022–Oct 2026 the business did $50,613,219.96 in revenue at 46.02% gross margin, online is 49% of 2026 revenue and growing; the next wave of viewers is store associates and e-commerce staff, plausibly 150–300 people. We assume: **(A1)** Meridian holds **Microsoft 365 E5** for all staff, so Power BI Pro is already licensed and Teams, SharePoint and Excel are the daily surfaces; **(A2)** there is **no Salesforce CRM** and no Data Cloud plan; **(A3)** the Level 3 Tableau platform exists and works: a certified published source, scheduled Prep flows, Pulse metrics, an embedded page and a governance pack; **(A4)** the data platform is a SQLite/warehouse estate IT intends to move to a cloud warehouse within two years, vendor undecided.

## Options

1. **Tableau standard.** Keep and extend the Level 3 platform; buy Viewer seats as the audience grows.
2. **Power BI standard.** Migrate distribution to Power BI over 24 months; keep Tableau Creator seats for the analytics team until the backlog clears, then decide.
3. **Coexistence.** Both tools indefinitely over one governed semantic layer (warehouse views + metric catalogue), each serving its natural audience.

## Criteria and scoring (1–5, higher is better)

| Criterion | Weight | 1. Tableau | 2. Power BI | 3. Coexist |
|---|---|---|---|---|
| 3-year licence cost shape (per-seat Viewers vs Pro already in E5) | 25 | 2 | 5 | 3 |
| Fit with existing estate (A1, A2: Teams, Excel, Entra, Purview) | 20 | 2 | 5 | 4 |
| Viewer adoption (store managers, associates) | 15 | 3 | 5 | 4 |
| Analyst productivity and exploration depth | 15 | 5 | 3 | 5 |
| Governance and lifecycle (certification, pipelines, Git) | 10 | 4 | 5 | 3 |
| Migration cost and risk (A3 sunk investment, retraining) | 10 | 5 | 2 | 3 |
| AI roadmap fit (Pulse/Agent vs Copilot/data agents under A1) | 5 | 3 | 4 | 4 |
| **Weighted total (÷100)** | 100 | **3.10** | **4.35** | **3.75** |

Arithmetic: Tableau 50+40+45+75+40+50+15 = 310; Power BI 125+100+75+45+50+20+20 = 435; Coexist 75+80+60+75+30+30+20 = 375.

## Recommendation

**Adopt Power BI as Meridian's distribution standard over 24 months (Option 2), with Tableau retained for the analytics team during the transition and a governed semantic layer beneath both from day one.** The two assumptions that decide it are A1 and A2: with Pro already paid for in E5, every additional viewer is free at the margin until a Fabric capacity is cheaper, and store teams already live in Teams and Excel, so adoption friction is lowest there; with no Salesforce footprint, Tableau's strongest ecosystem argument does not apply. Concretely: (1) move Revenue, Margin %, Orders, Online share and Return rate definitions into warehouse views and a written metric catalogue, and build a Power BI semantic model over them beside the certified Tableau source, reconciling $50,613,219.96 and 2025's $11,815,659.61 in both; (2) rebuild the ten most-used dashboards as Power BI apps for store and regional managers in the first two quarters; (3) keep six Creator seats and Pulse for the analytics team until the backlog is below ten workbooks, then re-decide; (4) hold the capacity decision until viewers exceed roughly 250, when the F64 crossover should be priced.

**When the opposite call is right.** If A1 fails (Meridian is on E3 without Power BI Pro, or on Google Workspace), the licence-shape advantage shrinks to a per-seat comparison that the sunk Tableau investment wins at 60 viewers; if A2 fails (Salesforce Commerce or Service Cloud is coming), Tableau's Data Cloud, Slack and Tableau Next integration becomes the estate-fit argument. Re-scoring only those two rows on the same weights (cost shape Tableau 4 / Power BI 2; estate fit 5 / 2) gives Tableau 4.30 against Power BI's 2.80. In either case: stay on Tableau, add Viewer seats, and still build the semantic layer.

## Risks and mitigations

1. **Two numbers for one metric during the transition.** Mitigation: the metric catalogue and a reconciliation test (revenue, Margin % 46.02%, Net Margin % 40.43%, orders 108,695) run after every change to the views; no dashboard ships in either tool until it passes.
2. **Analyst attrition and skills.** The team's Tableau fluency is an asset. Mitigation: Module 9's translation cheat sheet as the training spine; pair each Power BI rebuild with its Tableau author; keep Creator seats for 24 months.
3. **Capability regressions that stakeholders notice.** Set actions, parameter actions and data-driven zone visibility have no Power BI equivalent; Marcus's Drill-into-set gestures change. Mitigation: redesign with field parameters and bookmarks, demonstrate before cut-over, and document the gained Reset-all.

**Reversibility.** Because definitions live in views and a catalogue, not in either tool's model, Meridian can reverse this decision within a year at the cost of dashboards, not of truth. That is the condition under which this recommendation is safe to make.
