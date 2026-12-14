# Module 07 knowledge check: Sets, groups and dynamic interactivity

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains *Explore and analyze data*: create and use sets, groups and parameters; *Create content*: dashboard actions and interactivity).

1. **[TDA]** Which statement about a set created from the **Condition** tab is true?
   - A. Its members are fixed at creation time and change only through a set action
   - B. Its membership is re-evaluated at every query, so it follows the data
   - C. It can only be used on the Filters shelf
   - D. It can be edited by viewers through a set control

2. True or false: A group and a set can both be referenced inside a calculated field as a TRUE/FALSE value.

3. You drop the set `Selected Regions` on the Rows shelf of a bar chart. What appears?
   - A. One row per region in the set
   - B. Two rows, **In** and **Out**
   - C. An error: sets cannot be used as dimensions
   - D. One row per region, with set members highlighted

4. **[TDA]** A Change Set Values action is configured with *Assign values to set* and *Clearing the selection will: Remove all values from set*. The user clicks Camping, then clicks Hiking without holding Ctrl, then clicks empty space. What is the set after each click?
   - A. {Camping}, {Camping, Hiking}, {Camping, Hiking}
   - B. {Camping}, {Hiking}, {} (empty)
   - C. {Camping}, {Camping, Hiking}, {} (empty)
   - D. {Camping}, {Hiking}, {Hiking}

5. Which calculation implements proportional brushing (a coloured overlay of the selection on top of an unfiltered total bar)?
   - A. `SUM([Line Total])` with the set on the Filters shelf
   - B. `SUM(IF [Selected Regions] THEN [Line Total] END)` next to `SUM([Line Total])`
   - C. `{FIXED [Region] : SUM([Line Total])}`
   - D. `WINDOW_SUM(SUM([Line Total]))` partitioned by the set

6. A KPI tile shows only `SUM([Line Total])`. You want clicking it to set the string parameter `Selected KPI` to "Revenue". What must you add to the tile before the Change Parameter dialog will offer the right source field?
   - A. A string parameter control on the worksheet
   - B. A calculated field returning the constant `"Revenue"`, placed on Detail
   - C. The field `Line Total` on Color
   - D. Nothing: pick `Line Total` and set Aggregation to None

7. True or false: In a Change Parameter action, selecting three marks with Ctrl-click and Aggregation set to **Average** on a measure sends one value, the average of the three marks, to the parameter.

8. **[TDA]** Which field is eligible for *Control visibility using value* on a dashboard zone?
   - A. `SUM([Line Total]) > 1000000`
   - B. `[Region] = "West"`
   - C. `[View Mode] = "Map"` where `View Mode` is a string parameter
   - D. `IF SUM([Line Total]) > 0 THEN "Show" ELSE "Hide" END`

9. Which statement about **sheet swapping with a parameter** (the legacy pattern) versus **dynamic zone visibility** is correct?
   - A. Only sheet swapping can hide a filter card or a text object
   - B. Hidden zones under dynamic zone visibility still run their queries
   - C. Sheet swapping relies on an empty sheet collapsing inside a container, so a shown title or legend can break it
   - D. Dynamic zone visibility requires floating containers

10. **Scenario.** Marcus wants a single "Reset" button that returns the dashboard to its starting state: the trend back on Revenue, no regions selected, and the Year filter card back to all years. What can you deliver in Tableau Desktop, and what must you tell him? (2–4 sentences)

11. **Scenario.** Priya wants to click a region on the Drill-into-set dashboard and land on the Products dashboard already filtered to that region. A Navigation object does not carry the selection. Which action type and settings do you use? (2–3 sentences)

12. **[TDA]** Tomás asks for the products that are both in the Top 10 by revenue and have a return rate above 5%. In the Meridian data the result is empty. Which of these is the correct way to build it, and what explains the empty result?
   - A. A group of the top 10 products filtered by return rate; empty because groups cannot be filtered
   - B. A combined set, *Shared members in both sets*, of a Top N set and a Condition set on `Product Name`; empty because all ten top sellers are Water Sports gear, whose return rate is well under 5%
   - C. A combined set, *All members in both sets*; empty because the two sets are on different dimensions
   - D. A Top N set with the condition typed into the Top tab; empty because Top N sets ignore conditions

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Condition and Top sets are computed on every query; fixed (General tab) sets are static and are what set controls and set actions edit. |
| 2 | False | A set is TRUE/FALSE in a calc; a group is a dimension whose values are the group names. |
| 3 | B | A set on a shelf is a two-member dimension, In and Out, whose aliases you can rename; *Show Members in Set* switches to names. |
| 4 | B | Assign replaces membership on each plain click; clearing with *Remove all values* empties the set when the selection is cleared. |
| 5 | B | The conditional SUM returns NULL for rows outside the set, so it sums only the selection while the plain SUM keeps the total visible. Option A filters away the context. |
| 6 | B | The dialog only lists fields on the source sheet; a constant on Detail adds a value to the mark without changing the view. |
| 7 | True | The aggregation collapses the selected marks to one value; a parameter holds exactly one value, which is why multi-select on a dimension sends only the last mark. |
| 8 | C | Visibility fields must be boolean, single-valued and independent of the view; a parameter comparison qualifies, A and D depend on the view's aggregation, and B is row-level and multi-valued. |
| 9 | C | Swapping depends on an empty sheet collapsing; dynamic zone visibility hides any zone, skips hidden sheets' queries and works tiled or floating. |
| 10 | — | Model answer: a Reset sheet with a parameter action returns `Selected KPI` to Revenue; the set action's clearing behaviour (*Remove all values from set*) or a Menu *Remove values* action clears the regions; but no action can change a manual filter card, and Desktop has no Revert, so the Year filter resets only by hand or via the Revert button on Tableau Cloud/Server/Public. Say this up front rather than promising a one-click reset. |
| 11 | — | Model answer: a **Filter** action from Region Bar, run on **Menu**, whose target sheets are on the Products dashboard, with *Selected Fields* mapping Region → Region; Tableau navigates to the target dashboard and applies the filter in one gesture, and the Menu trigger shows it as a link in the tooltip. |
| 12 | B | Combined sets need two sets on the same dimension; *Shared members* is the intersection. The Top 10 are all Water Sports (category return rate 3.83%; the ten products range 2.86%–4.71%), so none clears 5%, while 189 products do. |
