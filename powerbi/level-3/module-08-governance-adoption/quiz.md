# Module 08 knowledge check: Governance and adoption

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the *Deploy and maintain assets* domain of that exam; **[DP-600]** in the style of the *Plan, implement, and manage a solution for data analytics* domain of the Fabric Analytics Engineer exam.

1. According to the Fabric adoption roadmap, which content ownership model does Meridian use when the analytics team owns and certifies the semantic model while Finance builds its own thin reports on it?
   - A. Business-led self-service BI
   - B. Managed self-service BI
   - C. Enterprise BI
   - D. Personal BI

2. True or false: A report in a personal workspace (My workspace) that twenty people open every day is still *personal* delivery scope, so no governance applies.

3. **[PL-300]** Which tenant setting must be configured so that only members of a specific security group can mark a semantic model as **Certified**?
   - A. Users can create workspaces
   - B. Certification (under Export and sharing settings), enabled for a security group
   - C. Allow service principals to use Fabric APIs
   - D. Make certified visuals the default

4. Viewers report that every interactive visual in the tenant is delayed by about 20 seconds, starting mid-morning and clearing by noon. Which statement best describes what is happening?
   - A. The semantic model lost its Promoted badge and must be re-endorsed
   - B. The capacity has been in overage for more than 10 minutes and the first throttling stage (interactive delay) is active; after 60 minutes interactive requests would be rejected
   - C. Sensitivity labels are encrypting query results
   - D. The admin scan API is running and locks the models

5. Which API answers the question "which semantic models load `sales_all.csv`, and who configured them?"
   - A. `GET /admin/activityevents`
   - B. `GET /datasets/{id}/refreshes`
   - C. `POST /admin/workspaces/getInfo` with `datasourceDetails=True`, then `GET /admin/workspaces/scanResult/{scanId}`
   - D. The Capacity Metrics app

6. True or false: The Activity Events admin API returns at most one day of events per call and retains about 30 days, so a 60-day inactivity check requires archived extracts.

7. **[DP-600]** You must rename the measure `Total Revenue` in the certified Prod model. Nine reports in Prod and two thin reports in a Finance workspace use it. What should you do first?
   - A. Rename it in Power BI Desktop and publish to Prod; dependent reports update automatically
   - B. Open impact analysis on the Prod model's lineage card to list every downstream item and viewer count, notify the contacts, then rename and deploy through the pipeline
   - C. Delete the measure and create a new one with the new name
   - D. Change the measure's display folder instead

8. Which workspace role combination lets Lena build thin reports on the certified model in her own Finance workspace without being able to edit or share Prod items?
   - A. Member in Prod
   - B. Contributor in Prod
   - C. Viewer in Prod plus Build permission on the semantic model
   - D. Admin in Dev

9. True or false: Fabric deployment pipelines include a built-in approval gate that blocks a deployment to Production until a named approver clicks Approve.

10. **[PL-300]** Which setting prevents a user from creating a public, anonymous link to a report that bypasses row-level security and sensitivity labels?
    - A. Export to Excel → Disabled
    - B. Publish to web → Disabled (or restricted to a group with "only allow existing codes")
    - C. Download reports → Disabled
    - D. Users can create workspaces → Disabled

11. **Scenario.** The activity report shows Tomás exported, downloaded and shared a report from his personal workspace, including one share to a `gmail` address and one publish-to-web event, and the admin scan shows his model is a Downloads-folder copy of `sales_all.csv`. Sam wants to "just delete it". What do you recommend, and in what order? (3–4 sentences)

12. **Scenario.** Lena asks whether Meridian should buy Pro licences for all 186 users or an F64 capacity. 180 users only view reports; 6 build. The team also wants deployment pipelines, XMLA, Direct Lake and Copilot. What is the shape of your answer, and which governance point must you make about the alternative "nobody needs a licence" suggestion from a store manager? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Managed self-service: a central team owns and certifies the model; the business builds reports on it with Build permission. |
| 2 | False | Delivery scope follows who depends on the content, not where it sits; it has become team or departmental scope and should move to a team workspace with an owner. |
| 3 | B | The Certification tenant setting names the security group allowed to certify and stores the process URL; Promoted needs only write permission. |
| 4 | B | A consistent 20-second delay is the interactive-delay throttling stage after 10 minutes of overage; check the Capacity Metrics app timepoint view. Endorsement and labels do not affect performance. |
| 5 | C | The admin scan (workspace info) returns structure: items, owners, `datasourceUsages` and `datasourceInstances`. Activity events record actions, refresh history records timing. |
| 6 | True | One-day windows, chained through `continuationUri`; retention about 30 days, hence the nightly archive. |
| 7 | B | Impact analysis in Prod shows every downstream item across workspaces; renaming in Desktop updates dependent measures but not reports, so notify first and deploy through the pipeline. |
| 8 | C | Build is a model-level permission that allows report authoring without a workspace role; Member and Contributor could edit or overwrite Prod items. |
| 9 | False | Pipelines have no native approval gate; approval is implemented as restricted pipeline access to the Prod stage plus a recorded sign-off, optionally enforced from Azure DevOps via the deployment REST API. |
| 10 | B | Publish to web creates an anonymous public URL with no RLS and no label protection; the other settings limit downloads or sprawl but not public links. |
| 11 | — | Model answer: first remove the public exposure: delete the publish-to-web embed code and revoke the external share, and tell Tomás why. Second, do not delete the report: its daily use proves a need, so migrate it to a team workspace (Merchandising) with a named owner. Third, rebuild it as a thin report on the certified Meridian Enterprise Model so the Downloads-folder copy can be retired, and record the case in the standards' "no personal production" rule with its one-month grace period. |
| 12 | — | Model answer: on licence cost alone 186 Pro seats (about $2,600 a month at 2026 list) are cheaper than a reserved F64 (about $5,000), but F64 brings the capacity features they want (pipelines, XMLA, Direct Lake, Copilot) plus free-licence viewers, so the real comparison is Pro for the 6 authors plus F64, with Dev and Test on a pausable F2. The "nobody needs a licence" route is publish to web, which is anonymous public access with no RLS or labels and is disabled by the standards; it is never an option for Meridian data. |
