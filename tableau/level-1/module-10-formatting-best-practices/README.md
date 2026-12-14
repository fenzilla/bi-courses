# Module 10: Formatting and visual best practices

**Course:** Tableau · Level 1 · Module 10
**Format:** 60 min lecture + 80–90 min lab + 15 min quiz
**Start from:** `Meridian-L1-M09.twbx` (Marcus's Sales Overview and Products dashboards from Module 9)
**Deliver:** `Meridian-L1-M10.twbx` (or the Tableau Public viz "Meridian L1 M10", hidden from your profile)

## What this module is

By the end of Module 9 Marcus's Sales Overview dashboard works: filters filter, the map maps, the KPI tiles update. Module 10 makes it something people trust at a glance. You learn how Tableau's formatting is layered (workbook, then worksheet, then field) so you set fonts and lines once instead of forty times; how to write custom number formats such as `$0.0,,"M"` and `0.0%` and where to put them so they follow a field onto every sheet; how to choose between categorical, sequential and diverging color and how to install a Meridian brand palette through a `Preferences.tps` file; how to add explanation to a chart with tooltips (including a whole chart inside a tooltip), annotations and the reference lines, bands, distributions and box plots of the Analytics pane; how to edit axes, hide headers and write titles that update themselves from a parameter; and finally the dashboard design principles, anti-patterns and accessibility rules a reviewer applies. The lab ends with a critique: you are handed a written description of a deliberately bad dashboard and asked to list its problems and rebuild it as a clean four-view dashboard.

## Learning objectives

By the end of this module you will be able to:

1. **Explain** the three levels of Tableau formatting (Format → Workbook, worksheet, field) and **predict** which setting wins when they conflict; **set** workbook defaults for fonts and lines.
2. **Write** custom number formats (`$0.0,,"M"`, `0.0%`, `#,##0;(#,##0)`, conditional `[>=1000000]…`) and date formats, and **apply** them through Default Properties so they follow the field.
3. **Choose** categorical, sequential or diverging color for a given question, **create** a custom palette in `Preferences.tps` and **assign** consistent colors per member across a workbook.
4. **Add** edited tooltips, a Viz in Tooltip filtered to the hovered mark, mark/point/area annotations, and reference lines whose value comes from a constant, an aggregate or a parameter.
5. **Edit** axes (fixed, independent, reversed, logarithmic, tick marks, titles), **hide** headers, and **build** titles and captions that insert parameters, including the sheet-title workaround for showing a filter's value on a dashboard.
6. **Critique** a dashboard against design principles (one question, Z-pattern, 4–6 views, whitespace, consistent color meaning, insight titles), **name** the anti-patterns present, and **rebuild** it accessibly (contrast, text size, alt text, color-blind-safe cues).

## Prerequisites

- Modules 1–9 of this course, in particular: dual axis (Module 5), parameters and the `Select Measure` parameter with its `Selected Measure` calculation (Module 6), `Margin %` (Module 7), and the dashboard, filter actions and fixed 1200 × 800 size from Module 9.
- `Meridian-L1-M09.twbx` with sheets **Revenue Trend**, **Revenue by Category**, **Store Map**, the KPI tiles and the **Sales Overview** and **Products** dashboards. The lab explains how to rebuild a minimal version if you do not have it.
- Python 3 (any recent version, standard library only) to compute the 2025 peak month in Part F. The expected result is given so the step can also be read rather than run.
- Data: `shared-data/data/L1-core/sales_all.csv`, `products.csv`, `stores.csv`.

## Estimated time

| Part | Time |
|---|---|
| Lecture (deck, 37 spec slides / 42 rendered incl. 5 quizzes) | 60 min |
| Lab 10 Parts A–G (theme, palette, formats, tooltip, reference lines, annotation, titles) | 55 min |
| Lab 10 Part H (critique and rebuild) | 30 min |
| Knowledge check (12 questions) | 15 min |

## Files in this folder

| File | What it is for |
|---|---|
| `README.md` | This overview |
| `deck.json` | Lecture deck spec; renders with `node tools/build_deck.js tableau/level-1/module-10-formatting-best-practices/deck.json` |
| `module-10-formatting-best-practices-slides.pptx` | The rendered lecture deck (build output of `deck.json`; do not edit by hand) |
| `lab.md` | Lab 10: Meridian theme, palette file, number formats, Viz in Tooltip, reference lines, annotation, dynamic titles, dashboard critique; saves `Meridian-L1-M10.twbx` |
| `quiz.md` | 12-question knowledge check with answer key; three questions in Tableau Desktop Specialist style |
| `snippets/Preferences.tps` | The 8-color Meridian categorical palette, valid XML, ready to copy into `My Tableau Repository` |
| `snippets/calculations.txt` | Every calculated field, tooltip tag and title string used in the lab |
| `snippets/peak_month_2025.py` | The Python check for Part F (prints July 2025 = $1,590,105.83) |

## How it fits the Meridian story

Marcus Oyelaran has to show the Sales Overview to Dana Whitfield next week and wants it to look like it came from a professional team. He also forwards a dashboard that Lena Okafor's finance team built in an afternoon and asks what is wrong with it. You answer both requests. The polished workbook keeps every number from earlier modules but shows them properly: $50.6M total revenue, 46.0% margin, an average-category line at $7,230,460 (= $50,613,219.96 ÷ 7), a movable monthly target, and an annotation on July 2025, the peak month of that year at $1,590,105.83, which you confirm yourself in Python before you label it. The critique exercise turns the anti-pattern list from the lecture into a habit.

Module 11 (Stories, publishing and sharing) opens `Meridian-L1-M10.twbx`, builds a five-point story from the formatted dashboards and publishes the workbook, so the formatting you do here is what Meridian's readers will actually see.

## Notes for instructors

- Everything in this module works in Tableau Public (Desktop edition) as well as Tableau Desktop; `Preferences.tps` is read from the same `My Tableau Repository` folder by both.
- The conditional number format `[>=1000000]$0.0,,"M";$0.0,"K"` is widely used but not prominently documented by Tableau; the lab marks it optional and gives a fallback.
- The alt-text entry point (dashboard object menu → Accessibility → Edit Alt Text) exists from Tableau 2023.1; menu wording varies slightly between releases. The lab tells students where to look rather than relying on an exact label.
- Sheet and field names in the lab follow the Module 9 lab and the Module 2 renames (`Line Total`, `Store Name`); the one step that depends on an exact spelling is the Viz in Tooltip filter (`filter="<Store Name>"`).
