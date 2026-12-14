# Lab 09: Copilot and AI in Power BI

**Course:** Power BI · Level 3 · Module 09
**Time:** 90 minutes (Parts A–C ≈ 50 min; Parts D–F ≈ 40 min)
**Stakeholder request:** Dana Whitfield, CEO, asks: "Get Copilot working on the Meridian model so the leadership team can ask it questions, and give me one page I can trust on returns." Sam Kowalczyk adds: "Nothing an AI produced goes live until someone has checked the number."
**You will build:** a Copilot-prepared semantic model (descriptions, synonyms, verified answers, AI data schema), reviewed Copilot measures with the three planted errors found and fixed, a rebuilt Returns overview page, a narrative visual, an AI classification of 50 complaints with a measured accuracy, and a Fabric data agent with a test log.
**Start from:** `Meridian-L3-M05.pbip` as Module 8 Part C left it (descriptions on `Total Revenue` and `Net Revenue`, republished as **Meridian Enterprise Model** in **Meridian Analytics (Dev)**); Modules 6, 7 and 8 produced no new project (or see *Rejoining* below)
**Save as:** `Meridian-L3-M09.pbip`

## Before you start

- Files needed:
  - `snippets/add_descriptions.csx` (Tabular Editor 2 script, Part A)
  - `snippets/copilot_outputs.md` (eight Copilot measures and a generated page, Parts B and C; **everyone** uses it)
  - `snippets/complaints.csv` (50 complaint texts, Part E)
  - `snippets/data_agent_questions.md` (Part F test sheet)
  - `snippets/lab09.dax` (answer key, every correct formula)
- Concepts from the lecture this lab exercises, in order: requirements and tenant settings ("What has to be true before Copilot works", "Where a Copilot prompt goes"); Prep data for AI, descriptions, synonyms, verified answers ("Prep data for AI: the eight steps" through "Demo: Prep data for AI on the Meridian model"); Copilot DAX, the review order and the failure modes ("Two Copilot answers to 'year over year revenue growth'" through "Demo: Copilot in the DAX query view"); report page critique, narrative visual, AI functions, data agents ("Report page generation and how to critique it" through "Configuring a Fabric data agent over the Meridian model"); governance ("Four layers of AI governance in Fabric", "Limits you should say out loud to stakeholders", the closing big idea).
- **Capacity.** Parts B–F use Copilot or Fabric features that need a workspace on your Fabric trial capacity with the Copilot tenant setting on (Module 8 set this up; if your trial has expired or the admin switch is off, see each part's **No capacity?** box). Part A works entirely in Desktop and Tabular Editor 2.
- **Product drift.** Copilot buttons, pane names and AI function names change monthly. Where this lab names a label it was correct for Desktop and Fabric in late 2026. If your screen differs, look for the same idea and write down the new name in your lab notes; the method is unchanged.

### Rejoining if you don't have the previous file

1. Open any Level 3 project with the Returns table, the `Time Calculations` calculation group and the `_Measures` table (`Meridian-L3-M04.pbip` or `Meridian-L3-M03.pbip` will do). If you have nothing from Level 3, follow `powerbi/level-3/starter/README.md` (30 minutes). **File → Save as** `Meridian-L3-M05.pbip` so step 1 of Part A is true.
2. If you did not do Module 4, you will not have `Customers[First Order Year]`; Part B2 creates it.
3. Publish the model to **Meridian Analytics (Dev)** on your Fabric trial capacity (**Home → Publish**) and rename the semantic model **Meridian Enterprise Model** in the Service (More options → Settings). Parts A6, B, C, D and F need it there.
4. Confirm a card with **Total Revenue** reads **$50,613,219.96** and **Return Count** reads **12,937**.

---

## Part A: Prepare the model for Copilot (≈20 min)

Copilot reasons over metadata. Everything in this part changes what Copilot *sees*, not what the model *computes*.

### A1. Descriptions on the 12 core measures (script)

1. Open `Meridian-L3-M05.pbip` in Power BI Desktop and **File → Save as** `Meridian-L3-M09` (Power BI project files). On the **External tools** ribbon tab click **Tabular Editor** (TE2 connects to the open model).
2. In Tabular Editor, open the **Advanced Scripting** tab (TE2 names it *C# Script* in some builds). Open `snippets/add_descriptions.csx` in a text editor, copy all of it, paste it into the script pane.
3. Press **F5** (Run). The output reads `12 descriptions set, 0 missing`. If it lists missing measures, you renamed them in an earlier module; edit the dictionary keys in the script to match and run again.
4. Press **Ctrl+S** to save the change back to the Desktop model. Switch to Desktop; in **Model view** select `Total Revenue` and expand **Properties → General**. The **Description** box shows "Net revenue in USD. Sum of Sales[LineTotal] …".
5. Read the twelve descriptions once. Each states what the number is, its grain or filter rule, its unit and, where there is one, the trap. This is the pattern for every description you write from now on.

### A2. Descriptions on the Level 2 and Level 3 measures (by hand)

6. Still in **Model view → Properties → Description**, write a description for each of these measures (one or two sentences, same four ingredients). Suggested text:

| Measure | Description |
|---|---|
| `Return Count` | Number of returns (rows in Returns). Dated by ReturnDate, so a month's returns include returns of earlier orders. |
| `Return Rate %` | Return Count ÷ Line Count. Returns by ReturnDate, lines by OrderDate; company average 7.63%. |
| `Total Refunds` | Refunded amount in USD, sum of Returns[RefundAmount]. Not subtracted from Total Revenue; see Net Revenue. |
| `Net Revenue` | Total Revenue minus Total Refunds, in USD. |
| `Online Revenue %` | Share of Total Revenue from the WEB store (Stores[Channel] = Online). 43.24% all years, rising each year. |
| `Revenue YoY %` | (Total Revenue − same period last year) ÷ same period last year, using Dates[Date]. 2026 is Jan–Oct only. |
| `Attainment %` | Total Revenue ÷ Target Revenue. Targets are store × category × month; 2026 targets run to December. |
| `Units On Hand` | Closing inventory at the last snapshot date in the filter context. Never sum across months. |

7. Add a table description to `Sales` ("One row per order line, 2022-01-01 to 2026-10-31. Revenue grain."), `Returns` ("One row per return, linked to Sales by OrderLineID. Six Reason values."), `Dates` ("Calendar 2022–2026. Fiscal year starts 1 October.") and `Targets` ("Monthly revenue targets at store × category grain, through Dec 2026.").

### A3. Hide what Copilot should not use

8. In **Model view** confirm these are hidden (hidden objects drop out of the AI schema automatically): every foreign key on `Sales`, `Returns`, `Targets`, `Inventory`, `Employees`; `Dates[DateKey]`, `Dates[MonthNumber]`, `Dates[DayOfWeek]` (sort columns); the whole `Security Region Access` table. Right-click → **Hide in report view** for anything still visible.

### A4. Synonyms

9. In **Model view** select the `Total Revenue` measure. In **Properties → General** find **Synonyms** and type `sales, turnover, income`.
10. Repeat: `Order Count` → `transactions, number of orders, baskets`; the `Stores` table → `shops, locations, branches`; `Return Count` → `returns, refunds count`; `Products[Category]` → `product line, department`.

> 📷 _Screenshot: Model view with Total Revenue selected; the Properties pane shows the Description text and the Synonyms box reading "sales, turnover, income"._

### A5. AI data schema and AI instructions

11. **Home → Prep data for AI**. On the **Simplify the data schema** tab, untick `Inventory`, `Targets`, `Employees`, `Security Region Access` (if listed) and `Time Calculations`. Keep `Sales`, `Returns`, `Products`, `Stores`, `Customers`, `Dates`, `Category`, `_Measures`. (If your build groups this differently, look for the tab that lists tables with checkboxes.)
12. On the **AI instructions** tab, enter:

```text
Revenue means the measure Total Revenue. Dates refer to OrderDate unless ship date is asked for.
Fiscal year starts 1 October; FY2026 is 2025-10-01 to 2026-09-30 (Dates[FiscalYear]).
Return Rate % is Return Count divided by Line Count, never divided by Order Count.
New customers in a year are customers whose first order was in that year.
ABC classes use 70% and 90% cumulative revenue thresholds.
Use existing measures in _Measures; do not re-sum Sales[LineTotal].
```

13. Click **Apply** (or **Save**), then **File → Save**.

### A6. Verified answers for five KPIs (Service)

14. **Home → Publish** to **Meridian Analytics (Dev)** on the trial capacity, replacing **Meridian Enterprise Model** (choose *Replace*; the Service keeps the name, the Promoted badge and the Module 8 descriptions). In the Power BI service open the **Meridian Executive** report (Module 05 Part H) in **Edit** mode.
15. Select the **Total Revenue** card. In the visual's header menu (the **…** / Copilot option) choose **Set up a verified answer**. Add trigger phrases: `total revenue`, `turnover`, `how much did we sell`. Save.
16. Repeat for cards (create them on a scratch page if the report lacks them) showing **Margin %** (`margin`, `profitability`), **Order Count** (`orders`, `transactions`), **Online Revenue %** (`online share`, `web share`) and **Return Rate %** (`return rate`, `how many returns as a share`).
17. Open the report's Copilot pane and ask `what was our turnover in 2025`. The response carries a verified-answer badge and reads **$11,815,659.61**.
18. Back in Desktop, **Home → Prep data for AI → Verified answers** lists the five (they sync from the Service). Save.

> **No capacity?** Do A1–A5 in full (Desktop only). For A6, write the five verified-answer definitions (KPI, visual, trigger phrases) in a text box on a page named `AI prep notes` so they are ready to apply later.

> ✅ **Checkpoint A:** In Tabular Editor, `Model.AllMeasures.Where(m => string.IsNullOrEmpty(m.Description)).Count()` (type it in the Advanced Scripting pane and run `Output(...)`) returns **0** for visible measures. The Prep data for AI schema shows **8** tables ticked. Copilot (or your notes) has **5** verified answers. The verified 2025 revenue answer is **$11,815,659.61** (REFERENCE_NUMBERS, Revenue by year).

## Part B: Copilot writes DAX; you review it (≈20 min)

Work in the **DAX query view** (**View → DAX query view**). Copilot's output there is a query with a `DEFINE` block, so you can run and check before anything touches the model.

### B1. Revenue by category for 2025 with share of total

1. Click **Copilot** in the DAX query view ribbon. Enter prompt pattern 1 from the lecture:

```text
Write a DAX query: revenue by Products[Category] for 2025 using Dates[Year],
with each category's share of the 2025 total. Use the existing measure
[Total Revenue]; do not re-sum LineTotal. Sort by revenue descending.
```

2. Click **Keep query** (or the equivalent accept button), then **Run**. Check the result against the table below (REFERENCE_NUMBERS, *2025 revenue by category*; shares computed as category ÷ $11,815,659.61):

| Category | Revenue | Share % |
|---|---|---|
| Water Sports | 4,634,831.55 | 39.23 |
| Camping | 1,718,974.56 | 14.55 |
| Climbing | 1,286,883.95 | 10.89 |
| Apparel | 1,247,188.08 | 10.56 |
| Footwear | 1,127,845.58 | 9.55 |
| Hiking | 1,121,234.36 | 9.49 |
| Accessories | 678,701.53 | 5.74 |

3. If Copilot wrote `SUM ( Sales[LineTotal] )` instead of `[Total Revenue]`, or a share whose denominator is `ALL ( Sales )` (which gives share of *all years*, Water Sports 9.16%), edit the query by hand to this and run again:

```dax
DEFINE
    MEASURE _Measures[Category Share of Year %] =
        DIVIDE (
            [Total Revenue],
            CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products[Category] ) )
        )
EVALUATE
    SUMMARIZECOLUMNS (
        Products[Category],
        TREATAS ( { 2025 }, Dates[Year] ),
        "Revenue", [Total Revenue],
        "Share %", [Category Share of Year %]
    )
ORDER BY [Revenue] DESC
```

4. When the numbers match, click **Update model with changes** (the link above the `DEFINE` block) and keep `Category Share of Year %`. Format it as Percentage, 2 dp.

### B2. Customer cohort retention by first-order year

5. New Copilot prompt:

```text
Write a DAX query showing customer cohort retention by first-order year:
rows = the year of each customer's first order, columns = Dates[Year],
value = distinct customers from that cohort who ordered in that year.
```

6. Run it. Look at the result critically. The common first draft is `DISTINCTCOUNT ( Sales[CustomerID] )` by `Dates[Year]` with no cohort at all; it shows **15,233** for 2025, which is every customer who ordered in 2025, not the 2025 cohort. If that is what you got, you have just seen the *wrong filter context* failure mode.
7. If `Customers[First Order Year]` does not exist (Module 4 created a monthly version), add it: select `Customers`, **Table tools → New column**:

```dax
First Order Year = YEAR ( CALCULATE ( MIN ( Sales[OrderDate] ) ) )
```

8. Re-prompt, this time as a specification:

```text
Use Customers[First Order Year] as the cohort. Define three measures:
Cohort Size = distinct Sales[CustomerID] ignoring any Dates filter;
Retained Customers = distinct Sales[CustomerID];
Retention % = Retained Customers / Cohort Size.
Return a table of First Order Year by Dates[Year] with Retained Customers.
```

9. Accept and run. Expected (computed from sales_all.csv: first order = min OrderDate per customer; retained = distinct customers of the cohort ordering in the year):

| First Order Year | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| 2022 | 11,410 | 7,336 | 7,525 | 7,783 | 6,893 |
| 2023 | | 5,288 | 3,511 | 3,600 | 3,225 |
| 2024 | | | 2,853 | 1,958 | 1,734 |
| 2025 | | | | 1,892 | 1,141 |
| 2026 | | | | | 1,283 |

10. If the query is wrong, replace the `DEFINE` block with:

```dax
DEFINE
    MEASURE _Measures[Cohort Size] =
        CALCULATE ( DISTINCTCOUNT ( Sales[CustomerID] ), REMOVEFILTERS ( Dates ) )
    MEASURE _Measures[Retained Customers] = DISTINCTCOUNT ( Sales[CustomerID] )
    MEASURE _Measures[Retention %] = DIVIDE ( [Retained Customers], [Cohort Size] )
EVALUATE
    SUMMARIZECOLUMNS (
        Customers[First Order Year], Dates[Year],
        "Retained", [Retained Customers], "Retention", [Retention %]
    )
```

11. **Update model with changes** for all three measures. In **Report view**, build a matrix (rows `Customers[First Order Year]`, columns `Dates[Year]`, values `Retention %`) on a new page `Cohorts (Copilot)` and confirm the 2025 cohort shows **60.31%** in 2026.

### B3. The review exercise: eight Copilot measures, three wrong

12. Open `snippets/copilot_outputs.md`. For each of the eight measures, create it in `_Measures` (**New measure**, paste) and run the review order: do the columns exist; evaluate for 2025; look at the total; add a second dimension; read the DAX. Record your verdict in a table on a page named `Copilot review` (a text box is fine): measure, 2025 value, reference value, PASS/FAIL, what is wrong.
13. Do not look at the key below until all eight are recorded. Then fix the failing ones using `snippets/lab09.dax` (the corrected DAX is also in the Answer key of this lab), and delete nothing; a fixed measure with the same name is what the capstone expects.

> **No capacity?** Skip B1 steps 1–2 and B2 steps 5–6, 8–9: paste the hand-written queries in steps 3 and 10 directly into the DAX query view and run them. B3 needs no Copilot at all. You will still see Copilot-style output and still find the three errors.

> ✅ **Checkpoint B:** `Category Share of Year %` for Water Sports in 2025 = **39.23%** and the total row = **100.00%**. The cohort matrix shows **1,892** for 2025/2025 and **1,141** for 2025/2026. The three planted errors are **Measure 2** (Revenue YoY % shows **2.67%** for 2025 instead of **12.90%**: denominator is `ALL ( Dates )`), **Measure 3** (New Customers shows **15,233** for 2025 instead of **1,892**: no first-order date), and **Measure 5** (ABC gives **171 / 95 / 77** A/B/C products instead of **130 / 96 / 117**: thresholds 80/95, not 70/90). The other five pass: Category share 39.23%, Return Rate % **7.63%** (2025: **7.51%**), Average Refund **$218.61**, Online Revenue % **43.24%** (2025: **45.65%**), Resellable Return % **59.85%**.

## Part C: Generate a Returns overview page and critique it (≈12 min)

1. In **Report view** open the **Copilot** pane (**Home → Copilot**). Prompt:

```text
Create a report page about returns: returns by category, by reason,
over time, and refund amounts.
```

2. Copilot builds a page. Rename it `Returns (Copilot draft)`. If you have no capacity, read the generated-page description at the end of `snippets/copilot_outputs.md` instead; it is what a typical draft looks like.
3. **Critique.** Add a text box on the page (or on `Copilot review`) and list at least **six** problems using the Level 1 Module 10 checklist. Expect to find most of these: more than eight visuals; a six-slice pie (and a donut) for categorical comparison; a daily line chart over five years (noise); a dual-axis combo chart; a 343-row table nobody will read; a value axis that does not start at zero; generic titles ("Count of ReturnID by Reason"); no slicer; cards with raw aggregations instead of the model's measures (`Count of OrderLineID` instead of `Return Rate %`).
4. **Verify the numbers.** Whatever the draft shows for total returns and refunds must equal **12,937** and **$2,828,135.51**. If a card used `Sum of ReturnQuantity` instead of a count, it will not.
5. **Rebuild.** **Insert → New page**, rename it **Returns overview**. Canvas 1280 × 720, gridlines and snap on. Build:

| Element | Visual | Fields | Notes |
|---|---|---|---|
| Title | Text box | `Returns overview: Wrong size drives a third of returns` | 20 pt bold |
| Year slicer | Slicer | `Dates[Year]` | vertical list |
| Return Rate % | Card | `Return Rate %` | 2 dp |
| Returns | Card | `Return Count` | whole number |
| Refunds | Card | `Total Refunds` | currency |
| Resellable % | Card | `Resellable Return %` | 2 dp |
| Reasons | Horizontal bar | `Returns[Reason]`, `Return Count`, sorted desc | title `Wrong size causes 34.8% of returns`; axis min 0 |
| Rate by category | Horizontal bar | `Products[Category]`, `Return Rate %`, sorted desc | title `Footwear and Apparel return 2–4× the other categories` |
| Trend | Line | `Dates[YearMonth]`, `Return Count` | title `Returns peak every December`; monthly, not daily |
| Condition | 100% stacked bar | `Returns[Condition]`, `Return Count` | one bar; title `60% of returns are resellable` |

6. Add a measure for the reason title (if you want it dynamic):

```dax
Return Reason Share % =
DIVIDE (
    COUNTROWS ( Returns ),
    CALCULATE ( COUNTROWS ( Returns ), REMOVEFILTERS ( Returns[Reason] ) )
)
```

7. Alt text on every visual; tab order title → cards → bars → trend → slicer (Module 10 habit). Delete the `Returns (Copilot draft)` page or hide it; keep your critique text.

> 📷 _Screenshot: the rebuilt Returns overview page: four cards across the top, Reasons bar chart with Wrong size longest at 4,499, Rate by category with Footwear 15.49% first, monthly trend below._

> ✅ **Checkpoint C:** Unfiltered: Return Count **12,937**, Total Refunds **$2,828,135.51**, Return Rate % **7.63%**, Resellable Return % **59.85%**. Reasons bar: Wrong size **4,499** (34.78%), Changed mind **2,589**, Defective **2,587**, Not as described **1,529**, Arrived late **1,066**, Duplicate order **667** (counts from returns.csv). Rate by category: Footwear **15.49%**, Apparel **13.65%** (REFERENCE_NUMBERS, Returns by category). Year slicer on 2025: Return Count **2,982**, Return Rate % **7.51%**.

## Part D: Narrative visual on the executive page (≈8 min)

1. In Desktop open `Meridian-Executive.pbix` (the thin **Meridian Executive** report from Module 05 Part H) and its **Executive** page; any page with the year slicer and revenue visuals will do. Publish it back to **Meridian Analytics (Dev)** when you finish this part. **Visualizations → Narrative**. Place it 1012 × 200, width 244, height 220 (right rail), or wherever the page has room.
2. In the visual's Copilot options choose **Summarize** → the visuals on this page, then switch to a custom prompt:

```text
Two sentences for the CEO: 2025 revenue versus 2024 and which category
led revenue. Use exact figures from the page. No adjectives.
```

3. Set the year slicer to 2025. Read the text. Compare every number: revenue **$11,815,659.61**, growth **12.90%**, top category **Water Sports** at **$4,634,831.55**. If the narrative rounds differently or states a growth figure that is not 12.9%, note it; this is why the next step exists.
4. Make the two headline numbers deterministic. Add a measure to `_Measures`:

```dax
Top Category Name =
MAXX ( TOPN ( 1, VALUES ( Products[Category] ), [Total Revenue] ), Products[Category] )
```

5. In the narrative visual switch Copilot off for a moment (or add a second, classic **Smart narrative** below it if your build keeps the two separate). Click **+ Value**, name it `YoY`, enter `[Revenue YoY %]`, format as percentage 1 dp, **Save**. Add a second value `TopCat` = `[Top Category Name]`. Type: `Revenue grew YoY versus the prior year; TopCat was the largest category.` and insert the two values where the words are.
6. Change the slicer to 2024 and back: the custom values update (**11.7%** for 2024, **12.9%** for 2025; Water Sports both years); the Copilot text regenerates.

> **No capacity?** Build only the classic Smart narrative with the two custom values (step 4–6). It needs no Copilot.

> ✅ **Checkpoint D:** With 2025 selected the narrative shows **12.9%** and **Water Sports**; with 2024 selected, **11.7%** and **Water Sports** (REFERENCE_NUMBERS, Revenue by year YoY %; Revenue by year × category).

## Part E: AI function: classify complaints into return reasons (≈15 min)

Tomás has 50 free-text complaints and wants them mapped to the six `Returns[Reason]` values without reading them all. The known reason is in the file so that you can measure accuracy.

1. In the Fabric portal open the lakehouse `meridian_lh` in **Meridian Fabric (Dev)** from Module 2 (or create one: **New item → Lakehouse**). **Upload → Files**: `snippets/complaints.csv` into `Files/`.
2. **New item → Notebook**, attach the lakehouse. In the first cell:

```python
# AI functions: names as of 2026. If the import fails, check
# learn.microsoft.com/fabric/data-science/ai-functions/overview for the current import.
import synapse.ml.aifunc as aifunc
import pandas as pd

df = pd.read_csv("/lakehouse/default/Files/complaints.csv")
reasons = ["Wrong size", "Changed mind", "Defective",
           "Not as described", "Arrived late", "Duplicate order"]
df["AI_Reason"] = df["ComplaintText"].ai.classify(*reasons)
df["Sentiment"] = df["ComplaintText"].ai.analyze_sentiment()
display(df[["ComplaintID", "KnownReason", "AI_Reason", "Sentiment"]])
```

3. Run it (first run takes a minute). Second cell, the accuracy:

```python
acc = (df["AI_Reason"] == df["KnownReason"]).mean()
print(f"accuracy {acc:.1%} on {len(df)} complaints")
cm = pd.crosstab(df["KnownReason"], df["AI_Reason"])
display(cm)
wrong = df[df["AI_Reason"] != df["KnownReason"]][["ComplaintID", "KnownReason", "AI_Reason", "ComplaintText"]]
display(wrong)
```

4. Read the misclassified rows. Decide for each whether the AI or the label is defensible (CP-014 "fit is not what I expected" and CP-043 "colour is nothing like the photo" are genuinely borderline). Write one sentence per misclassification in a markdown cell.
5. Optional, two more functions for Tomás: a Spanish translation for the Tampa store and a one-line reply draft.

```python
df["Text_ES"] = df["ComplaintText"].ai.translate("spanish")
df["Reply"] = df["ComplaintText"].ai.generate_response(
    "Write a one-sentence apology that names the product and the next step")
```

6. Write the result to the lakehouse as a Delta table and note the capacity cost: open the **Capacity metrics app** (Module 8) later and find the notebook's AI function calls under the Copilot/AI workload.

```python
spark.createDataFrame(df).write.mode("overwrite").saveAsTable("complaints_classified")
```

7. **Dataflow Gen2 alternative** (no code): **New item → Dataflow Gen2**, get data from the uploaded CSV, then look on the ribbon for the **AI** transforms group (text classification / sentiment). Choose `ComplaintText`, supply the six categories, and compare the new column to `KnownReason` with a conditional column `= 1 if equal`. The ribbon label has changed between releases; the function is the same.

> **No capacity?** Open `complaints.csv`, classify the first 15 complaints yourself without looking at `KnownReason`, then compare. Compute your accuracy the same way. Discuss: which ones did you hesitate on, and would a model hesitate on the same ones?

> ✅ **Checkpoint E:** The file has **50** rows; known counts are Wrong size **17**, Changed mind **10**, Defective **10**, Not as described **6**, Arrived late **4**, Duplicate order **3**. Your accuracy will vary by model version; **40 of 50 (80%) or better** is expected, and every `AI_Reason` value is one of the six labels (the function cannot invent a seventh). Record your exact figure.

## Part F: A Fabric data agent over the Meridian model (≈15 min)

1. In your workspace: **New item → Data agent** (called *AI skill* before 2025). Name it `Meridian Analyst`.
2. **Add data source** → the published Meridian semantic model. In the explorer tick only `Sales`, `Returns`, `Products`, `Stores`, `Customers`, `Dates`, `Category`, `_Measures`.
3. **Agent instructions** (the text box applies to every question): paste the six lines from Part A5 step 12.
4. **Data source instructions** for the semantic model: `Return Rate % is Return Count ÷ Line Count. Returns are dated by ReturnDate. 2026 data ends 31 October.`
5. If your release offers **Example queries** for semantic-model sources, add one: question `revenue by category for 2025 with share of total`, query = the `DEFINE … EVALUATE` block from Part B1 step 3. (Example queries were originally for SQL and KQL sources only; check the current docs. If the option is absent, put the same information in the instructions.)
6. Open `snippets/data_agent_questions.md`. Ask the five test questions one at a time in the test pane and fill the record sheet. Expected answers: 2025 revenue **$11,815,659.61**; top 2025 category **Water Sports $4,634,831.55**; return rate **7.63%**; Footwear **15.49%** and **Wrong size**; 2025 online share **45.65%**.
7. Ask the five follow-up questions in the snippet. At least one usually fails (FY2026 and "new customers" are the usual suspects). For each failure, add the suggested instruction, ask again and record whether it now passes.
8. **Publish** the agent and share it with your BI team security group only. Note in your record sheet which tenant setting controls who can use it (the Copilot and Azure OpenAI switch, scoped to a group).

> **No capacity?** Fill the record sheet's expected-answer column and, for each follow-up question, write the instruction you would add and why. Do the FY2026 case by hand: calendar 2026 Jan–Oct = $10,757,140.20 vs FY2026 = $12,961,664.15; the difference is exactly the kind of error an agent without the instruction makes.

> ✅ **Checkpoint F:** Five test questions answered; at least **4 of 5 PASS** after instructions; every FAIL has an instruction and a retest recorded. FY2026 revenue from the agent = **$12,961,664.15** once the fiscal-year instruction is in place.

## Wrap-up

- **File → Save** `Meridian-L3-M09.pbip` (saved as this name in Part A step 1). Publish to **Meridian Analytics (Dev)**, replacing **Meridian Enterprise Model**. Keep the notebook in `meridian_lh`'s workspace and the data agent next to the model.
- What you built: a Copilot-prepared model (descriptions on every visible measure, synonyms, AI schema, AI instructions, 5 verified answers); reviewed Copilot measures with three errors found and fixed; a defensible Returns overview page; a narrative with verified custom values; an AI classification with a measured accuracy; a data agent with a test log.
- What's next: Module 10, the capstone, opens this file. "Copilot-prepared model" and "AI review log" are rubric items.

## Stretch goals

1. **Linguistic schema.** In Desktop **Q&A setup → Manage terms / Export** the linguistic schema (YAML). Add a phrasing so that "stores sell products" and "customers buy products" are understood, import it, and ask Copilot `which shops sold the most kayaks in 2025`. — *Answer:* The phrasing block names the relationship `Sales` between `Stores` and `Products` with verbs `sell/sold`; after import the question resolves to Store × Product revenue. Top physical store for Water Sports overall is Denver S013 at $309,397.54 (REFERENCE_NUMBERS appendix); 2025 values vary, state your method.
2. **A fourth planted error.** Write your own plausible-but-wrong Copilot measure (for example `Revenue YTD` using `TOTALYTD` with the wrong year-end `"9/30"` when the question was calendar YTD) and swap review sheets with a neighbour. — *Answer:* Calendar YTD to 30 June 2025 = $4,921,695.53; the fiscal version gives Oct 2024–Jun 2025 instead, a larger number. The reviewer should catch it at step 2 of the review order.
3. **Cost.** In the Capacity metrics app find the CU consumption of your Part E notebook and your Part F test questions. Estimate the monthly cost if 20 analysts each ran the complaint classification on 1,000 rows a week. — *Answer:* Method, not a number: CUs per row × rows × runs, compared to the F64 trial's 64 CUs × seconds available; the point is that AI functions are per-row and scale linearly, so sample first.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Copilot button greyed out in Desktop | Not signed in, or no workspace on an F2+/P1+ capacity selected, or the tenant switch is off | Sign in; pick the trial workspace when prompted; ask Sam (admin portal → Copilot and Azure OpenAI) |
| Copilot replies "I can't answer that with this model" or picks `Inventory` | Model not prepared; Inventory still in the AI schema | Part A: descriptions, AI schema untick, AI instructions |
| `Update model with changes` is missing | The query has no `DEFINE MEASURE` block, or the measure name already exists | Make Copilot write DEFINE measures ("Define a measure called …"); rename or delete the existing one |
| Cohort query shows 15,233 for 2025 | Counting customers by order year, not by first-order year | Part B2 steps 7–10; the planted Measure 3 has the same bug |
| `import synapse.ml.aifunc` fails in the notebook | Older runtime or renamed package | Use Fabric runtime 1.3+; check the AI functions overview page for the current import line; `%pip install` only if the docs say so |
| Verified answer does not appear in Desktop | Not yet synced, or the report is on a different model | Refresh **Prep data for AI**; make sure the Service report uses the model you published in A6 |
| Data agent returns calendar 2026 for FY2026 | No fiscal-year instruction | Part F step 7 |

## Answer key

All formulas used in this lab, in order (also in `snippets/lab09.dax`):

```dax
-- B1
DEFINE
    MEASURE _Measures[Category Share of Year %] =
        DIVIDE ( [Total Revenue], CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products[Category] ) ) )
EVALUATE
    SUMMARIZECOLUMNS ( Products[Category], TREATAS ( { 2025 }, Dates[Year] ),
        "Revenue", [Total Revenue], "Share %", [Category Share of Year %] )
ORDER BY [Revenue] DESC

-- B2 (calculated column on Customers)
First Order Year = YEAR ( CALCULATE ( MIN ( Sales[OrderDate] ) ) )

Cohort Size = CALCULATE ( DISTINCTCOUNT ( Sales[CustomerID] ), REMOVEFILTERS ( Dates ) )
Retained Customers = DISTINCTCOUNT ( Sales[CustomerID] )
Retention % = DIVIDE ( [Retained Customers], [Cohort Size] )

-- B3 corrected planted errors
Revenue YoY % =
    VAR _py = CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( Dates[Date] ) )
    RETURN DIVIDE ( [Total Revenue] - _py, _py )

New Customers (Cohort) =
    CALCULATE (
        DISTINCTCOUNT ( Sales[CustomerID] ),
        TREATAS ( VALUES ( Dates[Year] ), Customers[First Order Year] ),
        REMOVEFILTERS ( Dates )
    )

ABC Class (Dynamic) =
    VAR _thisRev = [Total Revenue]
    VAR _all =
        CALCULATETABLE (
            ADDCOLUMNS ( VALUES ( Products[ProductID] ), "@rev", [Total Revenue] ),
            REMOVEFILTERS ( Products )
        )
    VAR _total = SUMX ( _all, [@rev] )
    VAR _cum = SUMX ( FILTER ( _all, [@rev] >= _thisRev ), [@rev] )
    VAR _share = DIVIDE ( _cum, _total )
    RETURN
        IF ( ISBLANK ( _thisRev ), BLANK (),
            SWITCH ( TRUE (), _share <= 0.70, "A", _share <= 0.90, "B", "C" ) )

-- B3 correct as provided
Return Rate % = DIVIDE ( COUNTROWS ( Returns ), COUNTROWS ( Sales ) )
Average Refund = AVERAGE ( Returns[RefundAmount] )
Online Revenue % = DIVIDE ( CALCULATE ( [Total Revenue], Stores[Channel] = "Online" ), [Total Revenue] )
Resellable Return % =
    DIVIDE ( CALCULATE ( COUNTROWS ( Returns ), Returns[Condition] = "Resellable" ), COUNTROWS ( Returns ) )

-- C
Return Reason Share % =
    DIVIDE ( COUNTROWS ( Returns ), CALCULATE ( COUNTROWS ( Returns ), REMOVEFILTERS ( Returns[Reason] ) ) )

-- D
Top Category Name =
    MAXX ( TOPN ( 1, VALUES ( Products[Category] ), [Total Revenue] ), Products[Category] )
```

**The three planted errors in `copilot_outputs.md`:**

| Measure | Error | Symptom | Reference |
|---|---|---|---|
| 2 Revenue YoY % | Denominator `CALCULATE ( [Total Revenue], ALL ( Dates ) )` = five-year total, not prior year | 2025 shows 2.67%, 2024 shows 2.17% | 12.90% / 11.73% |
| 3 New Customers (Cohort) | Plain `DISTINCTCOUNT` by order year; ignores first-order date | 2025 shows 15,233 | 1,892 |
| 5 ABC Class (Dynamic) | Thresholds 0.80 / 0.95 instead of Meridian's 0.70 / 0.90 | 171 A, 95 B, 77 C products | 130 / 96 / 117 |

Model critique for the generated page (Part C step 3), at least six of: 10 visuals (>8); pie with six slices; donut; daily line over five years; dual-axis combo; 343-row table; axis starting at 120; generic titles; no slicer; raw aggregations instead of model measures.

Checkpoint values:

| Checkpoint | Expected |
|---|---|
| A | 0 visible measures without a description; 8 tables in the AI schema; 5 verified answers; 2025 revenue $11,815,659.61 |
| B | Water Sports 2025 share 39.23%, total 100.00%; cohort 2025 = 1,892, retained 2026 = 1,141 (60.31%); errors in measures 2, 3, 5 |
| C | 12,937 returns; $2,828,135.51; 7.63%; 59.85%; Wrong size 4,499; Footwear 15.49%; 2025: 2,982 and 7.51% |
| D | 2025: 12.9%, Water Sports; 2024: 11.7%, Water Sports |
| E | 50 rows; known counts 17/10/10/6/4/3; accuracy ≥ 80% expected, record the exact figure |
| F | ≥ 4 of 5 PASS; FY2026 = $12,961,664.15 after instruction |
