# Module 09: Copilot and AI in Power BI

**Course:** Power BI · Level 3 (Advanced and Enterprise) · Module 09 of 10
**Estimated time:** 60–70 minutes lecture + 90 minutes lab
**Previous:** Module 08 Governance and adoption (`Meridian-L3-M05.pbip` with Module 8's descriptions, published as the **Meridian Enterprise Model** in **Meridian Analytics (Dev)** on your Fabric trial capacity; Modules 6–8 produced no new project) · **Next:** Module 10 Level 3 capstone (requires a Copilot-prepared model)

## Why this module exists

Dana Whitfield has seen a Copilot demo and wants "the AI thing" on the Meridian model by the end of the quarter. Sam Kowalczyk wants to know what it costs, where the data goes and who can switch it on. Tomás Reyes wants a returns page and a way to read 50 customer complaints without reading 50 customer complaints. This module shows you what Copilot and the Fabric AI features actually do in 2026, how to prepare a semantic model so that they give good answers, and, above all, how to **review** what they produce. An AI-generated measure is a draft from a fast, confident junior analyst: often right, sometimes subtly wrong, and never to be published before you have checked it against a number you trust.

## Learning objectives

After this module you can:

1. **Map** the Power BI and Fabric AI features (Copilot in Desktop, Copilot in the Service, standalone Copilot in Fabric, Fabric data agents, AI functions, the older AI visuals) to the question each one answers, and **state** the capacity, licence and tenant-setting requirements for each.
2. **Prepare** a semantic model for Copilot: descriptions on tables, columns and measures; synonyms; verified answers; the AI data schema; a linguistic schema; hiding technical columns.
3. **Write** prompts that get usable DAX out of Copilot (grain, names, filter context, "explain") and **review** the result for hallucinated columns, wrong filter context and wrong totals against `REFERENCE_NUMBERS.md`.
4. **Generate** a report page and a narrative visual with Copilot and **critique** both against the Level 1 Module 10 design checklist.
5. **Apply** an AI function (classification) to free text in a Fabric notebook or Dataflow Gen2 and **measure** its accuracy against known labels.
6. **Configure** a Fabric data agent over the Meridian model and **document** where it fails, and **explain** the governance controls for AI features (tenant settings, geo processing, sensitivity labels, auditing, capacity cost).

## Prerequisites

- Modules 01–08 of this level, especially Module 04 (cohort, ABC and YoY patterns, which you will see Copilot get wrong), Module 05 (Tabular Editor 2 C# scripts) and Module 08 (tenant settings, the admin portal).
- A Fabric trial capacity (F64-equivalent) with Copilot enabled by your tenant admin, for Parts B–F. **Every part has a no-capacity fallback** using `snippets/copilot_outputs.md`, so the lab can be completed entirely offline.
- Tabular Editor 2 (free) for Part A.
- Optional: Python basics from Module 02 for the notebook in Part E.

## Files in this module

| File | Purpose |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec (37 rendered slides, renders with `node tools/build_deck.js powerbi/level-3/module-09-copilot-ai/deck.json`) |
| `module-09-copilot-ai-slides.pptx` | Rendered deck |
| `lab.md` | Lab 09: prepare the model, Copilot DAX review, report page critique, narrative visual, AI classification, data agent (Parts A–F) |
| `quiz.md` | 12-question knowledge check, 3 marked [PL-300] / [DP-600] |
| `snippets/add_descriptions.csx` | Tabular Editor 2 script: descriptions for the 12 core measures and synonyms for Revenue, Orders and Stores |
| `snippets/copilot_outputs.md` | Eight "Copilot-generated" measures and one generated report-page description, three measures deliberately wrong. The fallback for students without Copilot; everyone uses it for the review exercise |
| `snippets/complaints.csv` | 50 synthetic customer complaint texts with the known return reason, for the AI classification exercise |
| `snippets/data_agent_questions.md` | Five example questions with expected answers for the Fabric data agent, plus failure cases to document |
| `snippets/lab09.dax` | Every correct measure from the lab, in order |

Snippet extensions outside the authoring guide's list: `.csx` (Tabular Editor 2 script), `.csv` (complaints) and `.md` (Copilot outputs and the data-agent record sheet).

Data used: the Meridian Enterprise Model as republished in Module 08 (all of `shared-data/data/`), `shared-data/data/L2-analyst/returns.csv` (12,937 returns, 6 reasons) and the synthetic `complaints.csv`. Reference values come from `shared-data/REFERENCE_NUMBERS.md`; values not listed there (returns by reason, cohort retention by first-order year, 2025 category shares) were computed with pandas over the shared CSVs by the same method and the method is stated at each checkpoint.

## How it fits the Meridian story

Module 08 published and governed the Meridian Enterprise Model. This module makes it **AI-ready** and teaches the team a review discipline for anything an AI produces. The descriptions, synonyms and verified answers you add are a graded item in the Module 10 capstone ("Copilot-prepared model"), and the testing rule from this module (every AI number is compared to a reference number before anyone sees it) is written into the Meridian BI standards document you drafted in Module 08. Lab deliverable: `Meridian-L3-M09.pbip`.

## A note on product change

Copilot and the Fabric AI features changed more between 2023 and 2026 than any other part of Power BI. Pane names, button labels, function names and capacity minimums move with monthly releases. Where this module names a label it is correct for Desktop and Fabric as of late 2026 to the best of our knowledge; where we are not sure, the text describes the location and says "check the current docs". The review discipline does not change.
