# Module 06: Tableau Pulse and AI

**Course:** Tableau · Level 3 · Module 06
**Time:** 65 min lecture + 90 min lab
**Start from:** `Meridian-L3-M05.twbx` and the published, certified data source *Meridian Sales (Certified)* from Module 1 (the lab's *Rejoining* section rebuilds a local equivalent in five steps)
**Deliver:** five Tableau Pulse metric definitions (Revenue, Margin %, Orders, Online Share %, Return Rate) with goals from the 2026 targets and a weekly digest, or the equivalent design document where Pulse is unavailable; `pulse-metrics-spec.md`; `Meridian-L3-M06.twbx` with the supporting check worksheets

## What this module is

Tableau markets several features under the word AI, and they are not alike. This module sorts them: **Tableau Pulse** (metric definitions → metrics with adjustable filters → generated insights → digests; Tableau Cloud only), **Tableau Agent** (formerly Einstein Copilot for Tableau: prompt-driven viz and calculation drafting in web authoring and Prep; Tableau+ licence), **Explain Data** (deterministic statistics about one mark; stable, licence-free), the retired **Ask Data** and **Data Stories**, and **Tableau Next / Agentforce analytics** as a platform direction described briefly and with hedges. The lecture teaches the Pulse object model, how to define a metric (measure, time dimension, definition and adjustable filters, goals, number format, insight settings), the insight types and how to check each, following and digests, Pulse's limits against dashboards, what Tableau Agent can do and the ways it fails quietly, how to run and read Explain Data, and the governance of AI features on a site. It ends with the discipline the whole module rests on: an AI sentence about Meridian is a claim until it matches a number in `REFERENCE_NUMBERS.md`.

The lab defines the five metrics on the certified source, validates the generated Revenue insights against reference numbers, reviews and corrects two Tableau Agent outputs, runs Explain Data on the Water Sports July 2025 anomaly and on the smallest store, and produces a metrics specification Sam can govern. Every part has a full fallback (design documents plus an audit of provided AI outputs in `snippets/ai_outputs.md`, which contains six planted errors) so students without Pulse or a Tableau+ licence do the same intellectual work.

## Learning objectives

By the end of this module you will be able to:

1. **Classify** Tableau's AI features (Pulse, Tableau Agent, Explain Data, retired Ask Data and Data Stories, Tableau Next) by what they do, where they run, what licence they need and whether their output can be recomputed.
2. **Define** a Pulse metric with the correct measure, aggregation, time dimension, definition and adjustable filters, goal and direction, number format and insight settings, including a ratio metric via an advanced definition, and **compute** the goal from `targets_monthly.csv`.
3. **Read** Pulse insight types (period over period, top contributors, unusual change, record high/low, current trend, risky monopoly) and **validate** each against `REFERENCE_NUMBERS.md`, recording Accept / Reject / Annotate verdicts in a validation log.
4. **Use** Tableau Agent (or review Agent-style outputs) to draft a viz and a calculation, and **detect and correct** its typical errors: wrong window offsets, average of ratios, share of the wrong quantity, wrong comparison period.
5. **Run** Explain Data on a mark, **distinguish** its proposals (underlying characteristics, contributing dimensions and measures, other things to look at) from causes, and **verify** one proposal by hand.
6. **Write** a governable Pulse metrics specification covering definitions, owners, goals, insight settings, validation numbers, enablement, data access, auditing and cost.

## Prerequisites

- Level 3 Modules 1–5. Module 1's certified published data source with the virtual connection data policy is what Pulse metrics are built on; Level 2 Module 5 (table calculations and Compute Using) and Module 9 (Explain Data introduction) are assumed.
- A Tableau Cloud site with Pulse enabled (a trial site works). Tableau Agent needs the Tableau+ edition with generative AI enabled; the lab does not require it. Tableau Desktop 2025.x for the check worksheets and Explain Data.
- Data: `shared-data/data/L1-core/` (sales, products, stores, dates), `shared-data/data/L2-analyst/targets_monthly.csv` and `returns.csv`.

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec, 34 slide objects (38 rendered; 4 quizzes). Render with `node tools/build_deck.js tableau/level-3/module-06-pulse-ai/deck.json` |
| `module-06-pulse-ai-slides.pptx` | Rendered deck (built from `deck.json` by `node tools/build_all.js tableau/level-3`; do not edit by hand) |
| `lab.md` | The lab: Parts A–E, fallbacks, checkpoints, troubleshooting, stretch goals, answer key |
| `quiz.md` | 13-question knowledge check with answer key; 3 questions in Certified Data Analyst style |
| `snippets/ai_outputs.md` | Eight Pulse-style insight sentences and four Agent-style calculation suggestions for the audit exercise; three sentences and three calculations are wrong on purpose |
| `snippets/pulse-metrics-spec-template.md` | Template for the Part E deliverable `pulse-metrics-spec.md` |

## How it fits the Meridian story

Dana Whitfield wants five numbers in her inbox every Monday with a sentence on what moved; Lena Okafor will not let an AI-written sentence reach her until Finance has checked it; Sam Kowalczyk needs a specification he can govern. The lab answers all three. The Revenue goal is the 2026 target monthly average, $13,252,487 ÷ 12 = $1,104,373.92. The generated insights are checked against the monthly series: October 2026 $786,398.48 is 31.79% below September and 15.70% above October 2025, Online is the top contributor (+$66,677.14), and July 2026 is the record month at $1,667,118.48. The provided AI outputs contain the errors a language model actually makes about Meridian: a "year to date" sentence that compares ten months to twelve (the truth is +13.18%), a flipped sign on Orders, the wrong top contributor, a 13-month "rolling 12", an average-of-ratios margin (44.61% instead of 46.02%) and a share of orders presented as a share of revenue. Explain Data on Water Sports July 2025 ($888,515.65, 919 lines) correctly describes a high-volume seasonal month, and on Meridian Portland ME ($242,526.19) it reports fewer records; the human finds the opening date, 19 June 2025, and that the store is the median performer since then. The resulting `pulse-metrics-spec.md` is the first draft of the AI-features policy in Module 7's governance pack and the Pulse deliverable of the Level 3 capstone.

## Checkpoints at a glance

| Part | Verify |
|---|---|
| A.1 Goal | 2026 target total $13,252,487; monthly average $1,104,373.92 |
| A Metrics | Oct 2026: Revenue $786,398.48 · Margin % 45.61% · Orders 2,094 · Online Share 48.38% · Return Rate (Order Date basis) 3.09%, Jul 2026 6.86% |
| B Insights | −31.79% vs Sep; +15.70% vs Oct 2025; Online +$66,677.14; record Jul 2026 $1,667,118.48; fallback: 3 of 8 sentences wrong (P3, P5, P7), P8 annotated |
| C Agent | Water Sports 2025 $4,634,831.55 / 39.23%; rolling 12 to Oct 2026 $13,068,366.99 (13-month error $13,748,062.63); Margin 46.02% vs 44.61%; 3 of 4 calcs wrong (A1, A3, A4) |
| D Explain Data | WS Jul 2025 $888,515.65, 919 lines, avg line $966.83 vs $909.71; Portland ME $242,526.19, 814 lines, opened 2025-06-19, rank 20 of 39 since opening |
| E Spec | 5 metrics with validation numbers; 12-row validation log; 6 planted errors found |

## A note on volatility

Pulse, Tableau Agent and their licensing are among the fastest-changing parts of Tableau. The deck and lab describe locations and behaviour as of 2026 and tell students to treat the Tableau Help pages as the authority when a label differs. Where a feature might not exist on a given site (advanced definitions for ratios, Slack or Teams digests, the Agent panel), the lab says so and provides a fallback rather than asserting the feature.

## What's next

Module 7 (Governance and administration) folds the spec's governance notes into Meridian's governance framework, uses Admin Insights to audit Pulse activity, and designs the site roles, groups and permission templates that the AI features inherit.
