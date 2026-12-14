# Deck spec format (`deck.json`)

Every module folder contains a `deck.json`. `tools/build_deck.js` renders it to `<module>-slides.pptx`.
Render one: `node tools/build_deck.js powerbi/level-1/module-05/deck.json`. Render all: `node tools/build_all.js`.

## Top level

```json
{
  "course": "powerbi | tableau | claude",
  "courseTitle": "Power BI",            // shown in footer
  "level": 1, "module": 5,
  "title": "Data modeling fundamentals",
  "subtitle": "One line under the title",
  "icon": "FaProjectDiagram",          // react-icons name (Fa*, Md*, Bi*, Tb*), used on title slide
  "slides": [ ... ]
}
```

## Slide types

Every slide object has `"type"` and **must** have `"notes"` (speaker notes: 60–200 words, written as what the instructor would say; self-paced students read these as the lecture). Keep text short; the renderer shrinks fonts to fit but will not go below readable sizes, so respect the limits below.

| type | fields | limits |
|---|---|---|
| `title` | `subtitle?`, `icon?` | first slide of every deck |
| `agenda` | `items[]` | 4–10 items |
| `section` | `number`, `title`, `kicker?` | use 3–6 per deck |
| `bullets` | `title`, `bullets[]` (string or `{text, level:1}`), optional ONE of `callout {heading, text, icon?}`, `icon`, `image` (placeholder description) | ≤6 bullets, ≤90 chars each |
| `two_column` | `title`, `left {heading, bullets[]}`, `right {heading, bullets[]}` | ≤6 bullets per side |
| `cards` | `title`, `cards[] {icon, heading, text (string or string[])}` | 2–6 cards; text ≤140 chars |
| `steps` | `title`, `steps[] {heading, text}` | 3–5 horizontal, 6–8 vertical |
| `compare` | `title`, `left_heading`, `right_heading`, `rows[]` (2-tuple or 3-tuple with row label first) | ≤6 rows |
| `table` | `title`, `headers[]`, `rows[][]`, `caption?`, `colW?` | ≤6 cols, ≤10 rows |
| `code` | `title`, `language`, `code` (use \n), `explain[]?`, `caption?` | ≤14 lines, ≤70 chars/line |
| `stat` | `title`, `stats[] {value, label}`, `caption?` | 2–4 stats |
| `big_idea` | `text`, `attribution?` | ≤140 chars |
| `demo` | `title`, `steps[]`, `watch_for[]` | ≤7 steps, ≤4 watch items |
| `quiz` | `question`, `options[]`, `answer` (0-based), `explanation` | 3–4 options; renders question + answer slides |
| `image` | `title`, `image` (what the screenshot should show), `bullets[]?` | placeholder for an instructor screenshot |
| `diagram_flow` | `title`, `boxes[] {icon, label, text?}`, `caption?` | 3–6 boxes |
| `diagram_star` | `title`, `center {label, text?}`, `satellites[] {label, text?}`, `caption?` | 3–6 satellites |
| `diagram_layers` | `title`, `layers[] {label, items[]}` | 3–6 layers, top first |
| `lab` | `title`, `summary`, `tasks[]`, `duration`, `deliverable`, `files` | hand-off slide, ≤6 tasks |
| `summary` | `title?`, `bullets[]` | 3–6 takeaways |
| `resources` | `links[] {label, url}` | ≤6 |
| `closing` | `title`, `text` | last slide |

## Required deck shape (25–45 rendered slides)

1. `title`
2. `agenda`
3. For each topic (3–6 topics): `section` → 3–6 content slides mixing types (never three `bullets` in a row) → optionally a `demo` → a `quiz`
4. `lab` hand-off
5. `summary`
6. `resources`
7. `closing`

Icons: any name from react-icons `fa` (FaDatabase, FaChartBar, FaTable, FaFilter, FaProjectDiagram, FaCalculator, FaLightbulb, FaBroom, FaCogs, FaLock, FaCloud, FaUsers, FaMapMarkedAlt, FaClock, FaLayerGroup, FaExchangeAlt, FaSearch, FaCode, FaRobot, FaBolt, FaCheck, FaExclamationTriangle, FaBook, FaTools, FaPlug, FaSitemap, FaServer, FaKey, FaRocket, FaEye, FaChartLine, FaChartPie, FaTachometerAlt, FaGlobe, FaFileAlt, FaMobileAlt, FaPalette, FaQuestionCircle, FaShareAlt, FaSyncAlt, FaHistory, FaBalanceScale, FaRoute, FaBrain, FaTerminal, FaFolderOpen, FaCalendarAlt, FaStore, FaShoppingCart, FaBoxes, FaUndo, FaBullseye, FaMemory, FaMicrochip, FaShieldAlt, FaUserShield, FaCodeBranch, FaGitAlt, FaPuzzlePiece, FaListOl, FaCompress, FaExpand), `md` (MdDashboard, MdInsights, MdTimeline, MdOutlineSecurity, MdCompareArrows), `bi` (BiData, BiGitMerge), `tb` (TbBrandTableau, TbChartDots).
