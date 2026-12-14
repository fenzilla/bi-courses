# Module 03 knowledge check: Advanced dashboard design and design systems

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domain *Create content*: dashboard objects, layout, actions, dynamic zone visibility, formatting and accessibility).

1. In the four-layer model of a dashboard design system, where should a change to the Water Sports color be made?
   - A. On each dashboard that shows Water Sports
   - B. In the token layer (`Preferences.tps` and the field's Default Properties → Color), so every component, template and product inherits it
   - C. In the template dashboard only
   - D. In the component sheet for the ranked bar

2. **[TDA]** Which `type` attribute in `Preferences.tps` creates a palette that Tableau offers with the **Stepped Color** and **Reversed** options and that interpolates between the listed colors?
   - A. `regular`
   - B. `categorical`
   - C. `ordered-sequential`
   - D. `highlight`

3. True or false: After editing `Preferences.tps`, the new palettes appear in Edit Colors as soon as you open the Color card, without restarting Tableau Desktop.

4. Which field is **not** accepted under **Control visibility using value** for a dashboard zone?
   - A. A Boolean parameter
   - B. `[Active Tab] = "Overview"`
   - C. `SUM([Line Total]) > 0`
   - D. `{ FIXED : COUNT([Order ID]) } = 0`

5. **[TDA]** A Change Parameter action drives the tab row. When a user clicks the Products tab and then clicks an empty part of the dashboard, the Overview reappears. What is the fix?
   - A. Set the action to run on Hover
   - B. Set *Clearing the selection will* to **Keep current value**
   - C. Make the tab sheets floating
   - D. Change the parameter to a Boolean

6. The empty-state calculation `No Rows = { FIXED : COUNT([Order ID]) } = 0` never becomes true even when the Region and Format filters return nothing. Why?
   - A. FIXED LODs cannot return zero
   - B. The filters are ordinary dimension filters; FIXED expressions are computed before them, so they must be added to context
   - C. COUNT should be COUNTD
   - D. Dynamic zone visibility does not support LOD expressions

7. True or false: `ISMEMBEROF("Meridian Analysts")` returns true in Tableau Desktop for any author who is a member of that group on the Cloud site, even when Desktop is not signed in.

8. **[TDA]** You copy a worksheet from the library workbook into a new workbook and want it to read a different data source with differently named fields. Which sequence is correct?
   - A. Data → Replace Data Source, then right-click each red field → Replace References
   - B. Edit the .twb connection element to point at the new file
   - C. Delete the sheet and rebuild it on the new source
   - D. Data → Edit Data Source → rename the new source to match the old one

9. Which edit to a copy of a `.twb` is considered safe in this module?
   - A. Changing `palette="Tableau 20"` to `palette="Meridian"` on `<encoding type="palette">` elements
   - B. Renaming internal field names such as `[none:Category:nk]`
   - C. Rewriting the `<datasources>` block
   - D. Deleting a `<zone>` from a dashboard

10. Moss `#97BC62` on white has a contrast ratio of 2.17:1. Which uses are acceptable under WCAG 2.1 AA?
    - A. Body text labels
    - B. Large (18 pt) headings
    - C. Bars and lines that must be distinguishable from the background
    - D. None of the above; use it only as a categorical hue beside a labelled, darker neighbour

11. **Scenario.** Marcus wants store managers to check target attainment on their phones in the stock room, while Dana wants the same numbers on a 1400 × 900 executive page. The team proposes one dashboard with device layouts. What would you advise and why? (2–3 sentences)

12. **Scenario.** Priya asks why her Web Sessions Overview, built from the template with all three tabs, loads in 7 seconds although only the Overview tab is visible, breaking the 3-second executive budget. Explain the cause and two fixes. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Changes flow upward from tokens; editing products or templates directly restarts drift. |
| 2 | C | `ordered-sequential` (and `ordered-diverging`) are interpolated, ordered palettes with Stepped Color and Reversed; `regular` is categorical; `categorical` and `highlight` are not palette types. |
| 3 | False | Preferences are read at startup; quit and restart Desktop (and validate the XML first, since a malformed file is ignored silently). |
| 4 | C | Visibility fields must be boolean, single-valued and independent of the view; an ordinary aggregate depends on the view. Parameters, constants, FIXED LODs and user functions qualify. |
| 5 | B | With the default clearing behaviour the parameter reverts on deselect; Keep current value holds the tab. |
| 6 | B | FIXED level-of-detail expressions ignore dimension filters unless those filters are context filters (Add to Context). |
| 7 | False | User functions resolve against the signed-in server session; unsigned Desktop returns false, hence the Preview Role parameter fallback. |
| 8 | A | Replace Data Source retargets every sheet; unmatched fields turn red and Replace References maps each to its equivalent. |
| 9 | A | Attribute value substitution on encodings is safe; internal names, the datasources block and the zones tree are structural and corrupt the workbook. |
| 10 | D | 2.17:1 fails 4.5:1 (text), 3:1 (large text) and 3:1 (non-text marks); it may only sit next to labelled, darker marks. |
| 11 | — | Model answer: build two products from two templates. Device layouts share sheets designed for 1400 px and still load every sheet, so the phone view is a compromise; the store managers' task is a daily check, so it deserves a separate phone dashboard from the Operational template (fewer marks, one KPI column, status by shape and color). Dana's page stays Fixed 1400 × 900 from the Overview template; both read the same certified source. |
| 12 | — | Model answer: dynamic zone visibility hides rendering, not querying, so all sheets on all three tabs are queried at load; hidden tabs count toward the sheet and mark budget. Fixes: extract the 300,000-row CSV rather than querying it live; reduce sheets per tab or split Products and Devices into separate dashboards reached by navigation buttons; and remove Only Relevant Values from filters. Measure with Performance Recording. |
