# Meridian dashboard design system — v1.0 (template for Part F)

Owner: <you>, Meridian analytics team · Reviewed by: Dana Whitfield (sponsor), Sam Kowalczyk (publishing) · Date: <date>
Library workbook: `Meridian-Design-System.twbx` (published to project **Design System**, locked) · Palette file: `Preferences.tps`

## 1. Tokens

### Color
| Token | Hex | Contrast on white | May carry text? | Use |
|---|---|---|---|---|
| forest | #2C5F2D | 7.55:1 | yes | primary mark, Water Sports, active tab, positive arrow |
| ... | | | | |

Palettes: `Meridian` (categorical, 8) · `Meridian Green` (sequential, 7) · `Meridian Amber-Slate` (diverging, 7; center set explicitly).

### Type scale
| Token | Font | Use |
|---|---|---|
| Display | Tableau Semibold 20 | dashboard header |
| Heading | Tableau Semibold 14 (KPI number 28) | sheet titles, KPI values |
| Body | Tableau Book 10 | axes, labels, tooltips, tables |
| Caption | Tableau Book 9, #5F6B6E | footnotes, as-of, source |

### Spacing
Unit 8 px. Outer padding 8; gutter 16; header 72; tab row 40; KPI row 120; canvas Fixed 1400 × 900.

### Number formats
Currency `$#,##0.0,,"M"` on tiles, `$#,##0` on tables; percentages `0.0%`; counts `#,##0`.

## 2. Components
| Component | Sheet | Inputs (parameters/fields) | Format notes |
|---|---|---|---|
| KPI tile | KPI Revenue / KPI Orders / KPI Margin | Selected Year | number 28 Semibold, arrow + signed % in Body, forest/amber by direction |
| Header | Header | Selected Year | Display, left-aligned, As Of Caption right |
| Trend line | Trend Monthly | measure | forest line, 1.5 px, no gridlines, axis Body |
| Ranked bar | Ranked Category | dimension | charcoal single color unless color is reused elsewhere |
| Highlight table | Category x Year | measure | Meridian Green, Stepped 7 |
| Map | Store Map | Region | Meridian by Region, 75% opacity, white border |
| Tab row | Tab Overview / Products / Stores | Active Tab | Text mark; Is Active on Color: forest / #5F6B6E |
| Filter pane | floating container | Show Filters | white, 1 px #CDDBC9 border, 16 px padding |
| Empty state | Empty State | No Rows | Body text, centered |

## 3. Templates
| Template | Audience | Canvas | Budget | Zones |
|---|---|---|---|---|
| Overview (executive) | Dana, VPs | Fixed 1400 × 900 | < 3 s, 6 sheets, 2,000 marks | header, tabs, KPI row, trend, ranked bar |
| Operational | store managers | Fixed 1400 × 900 + phone dashboard | < 5 s, 8 sheets | ... |
| Detail (exploratory) | analysts | Range 1200 × 800 – 1800 × 1100 | < 10 s, 10 sheets | ... analyst zone |

## 4. Usage rules
1. Assign palettes to fields with Default Properties > Color, never per sheet.
2. ...

## 5. Do / Don't
| Do | Don't |
|---|---|
| Copy a component sheet from the library and Replace Data Source | Rebuild a KPI tile from scratch |
| ... | ... |

## 6. Accessibility statement
Contrast computed with `contrast_check.py` (WCAG 2.1 formula) on <date>. Text uses charcoal #36454F (9.9:1). Minimum font 9 pt. Every sheet has a caption. Keyboard path tested: Tab → Enter → arrows → Esc. View Data enabled.

## 7. Change log
| Version | Date | Change | Products re-applied |
|---|---|---|---|
| 1.0 | | initial | Sales Overview, Web Sessions Overview |
