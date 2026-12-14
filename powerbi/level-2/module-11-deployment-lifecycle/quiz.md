# Module 11 knowledge check: Deployment and lifecycle management

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the *Deploy and maintain assets* domain of that exam.

1. Which of the following is stored inside the `definition/` folder of a Power BI Project's `.SemanticModel` folder?
   - A. The imported data as `cache.abf`
   - B. One TMDL file per table, plus `model.tmdl`, `relationships.tmdl` and `expressions.tmdl`
   - C. The report pages as JSON
   - D. The `.pbix` the project was created from

2. True or false: In TMDL, nesting is expressed by indentation, and a measure's properties such as `description` and `formatString` appear as `name: value` lines indented under the measure.

3. You run `git status` after your first `git add -A` and see `Meridian-L2-M11.SemanticModel/.pbi/cache.abf` listed as a new file. What should you do before committing?
   - A. Commit it; Git compresses binaries well
   - B. Delete the file; Desktop does not need it
   - C. Add `**/.pbi/cache.abf` to `.gitignore` and unstage it
   - D. Rename it to `cache.txt` so Git can diff it

4. **[PL-300]** Your team connects the workspace *Meridian Analytics (Dev)* to the `main` branch of an Azure DevOps repository. A developer merges a pull request into `main`. What happens in the workspace?
   - A. The workspace updates automatically within seconds
   - B. The Source control pane shows an incoming update that a workspace member applies
   - C. A new deployment pipeline stage is created
   - D. Nothing; Git integration is one-way from the workspace to the repository

5. In a deployment pipeline, where is a parameter rule for `DataFolder` configured so that the Test stage reads a different folder?
   - A. On the Development stage's semantic model
   - B. In Power BI Desktop before publishing
   - C. On the Test stage's semantic model, in its deployment rules
   - D. In the workspace settings of Production

6. True or false: After you deploy into a stage that has a parameter rule, the data in that stage changes immediately, without a refresh.

7. **[PL-300]** A report author with Build permission connects Power BI Desktop to the certified semantic model using **Get data → Power BI semantic models** and builds a new report. Which statement is true?
   - A. The report contains a full copy of the model and must be refreshed separately
   - B. The report has a live connection; it contains no tables of its own and inherits the model's RLS and measures
   - C. The report can only be published to the same workspace as the model
   - D. The author must own the model to publish the report

8. **[PL-300]** Which endorsement level can be applied only by users whom the tenant administrator has authorised?
   - A. Promoted
   - B. Discoverable
   - C. Certified
   - D. Featured

9. Which feature answers the question "if I rename this measure, which reports in which workspaces will break?"
   - A. Usage metrics report
   - B. Refresh history
   - C. Impact analysis from lineage view
   - D. Deployment pipeline Compare

10. **[PL-300]** A semantic model is in a workspace on a Pro license using shared capacity. A developer tries to connect Tabular Editor to the workspace's XMLA endpoint. What is the outcome?
    - A. Connection succeeds read-write
    - B. Connection succeeds read-only
    - C. Connection fails; the XMLA endpoint requires Fabric, Premium or PPU capacity
    - D. Connection succeeds only from SQL Server Management Studio

11. **Scenario.** Lena asks you to rename `Total Revenue` to `Gross Revenue` because Finance now distinguishes it from `Net Revenue`. Three thin reports in other workspaces use `Total Revenue`. What do you do, and in what order? (3–4 sentences)

12. **Scenario.** Sam notices the Prod refresh failed at 06:00 and nobody knew until Dana opened the report at 09:00. Which two settings on the Prod semantic model fix the "nobody knew" part, and where would you look first to find out why it failed? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | `definition/` holds the TMDL model definition. `cache.abf` lives in `.pbi/`, report JSON in the `.Report` folder, and the pbix is not part of the project. |
| 2 | True | TMDL is indentation-based with `name: value` property lines; that is what makes it diff-friendly. |
| 3 | C | The cache is large, binary and rebuilt on refresh. Ignore it (and `localSettings.json`); never commit it. |
| 4 | B | Fabric Git integration does not auto-apply branch changes; Source control shows an Update that someone applies deliberately. |
| 5 | C | Rules belong to the target stage and are set on the item (here the semantic model) in that stage. |
| 6 | False | The rule rewrites the parameter on deploy; the data changes only after the stage's model is refreshed. |
| 7 | B | A thin report live-connects: no Power Query, no data, model-level RLS and measures inherited. It can be published to any workspace the author can access. |
| 8 | C | Promoted is self-service for contributors; Certified requires tenant-admin-enabled certification and membership of the authorised group. Discoverable is a separate flag. |
| 9 | C | Impact analysis lists downstream reports and dashboards across workspaces with viewer counts, and can notify their owners. |
| 10 | C | Pro workspaces on shared capacity expose no XMLA endpoint. On capacity it defaults to read-only and an admin can enable read-write. |
| 11 | — | Model answer: run impact analysis on the Prod model to list the three reports and their owners. Make the change additive on a feature branch: add `Gross Revenue = SUM ( Sales[LineTotal] )` and keep `Total Revenue` as an alias returning `[Gross Revenue]`, with a description saying it is deprecated. Merge via PR, deploy Dev → Test → Prod, and use Notify contacts to give owners a release to migrate. Remove `Total Revenue` only after lineage shows no dependents. |
| 12 | — | Model answer: in the Prod model's Settings → Refresh, enable failure notifications to the owner and add Sam as a contact (contacts beyond the owner need the workspace on capacity), and keep the schedule so failures are predictable. To diagnose, open Refresh history for that run and read the error text; most failures are expired credentials or an offline gateway. |
