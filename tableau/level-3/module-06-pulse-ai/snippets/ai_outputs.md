# Provided AI outputs for Lab 6 (fallback and audit material)

Use this file in **Part B** (if your site has no Pulse, or in addition to your live insights) and in **Part C** (if your site has no Tableau Agent). The sentences and calculations below are written in the style Tableau Pulse and Tableau Agent produce. Some of them are wrong on purpose. Your job is to put every one through the validation log in `lab.md` and decide: **Accept**, **Reject** (with the correct value) or **Annotate** (right number, needs a caveat).

Do not read the answer key in `lab.md` until you have logged all twelve.

Context for the Pulse sentences: metric **Revenue** = SUM(Line Total) by Order Date on *Meridian Sales (Certified)*; current period **October 2026** (the last complete month in the data); comparison periods: previous month (September 2026) and same month last year (October 2025). "Year to date" means 1 January to 31 October 2026.

## Part 1: Pulse-style insight sentences (8)

| # | Insight type | Sentence |
|---|---|---|
| P1 | Period over period | Revenue for October 2026 was **$786,398**, down **31.8%** from September 2026 ($1,152,826). |
| P2 | Period over period (prior year) | Compared with October 2025, Revenue is up **15.7%** (+$106,703). |
| P3 | Top contributors | **West** was the top contributor to the increase versus October 2025, adding **$25,899**. |
| P4 | Record high | July 2026 set a **record high** for Revenue at **$1,667,118**, 4.8% above the previous record (July 2025, $1,590,106). |
| P5 | Current trend | Year to date, Revenue is **$10,757,140**, **8.96% below** the same period last year. |
| P6 | Current trend | Revenue over the trailing 12 months is **$13,068,367**, up **13.2%** on the prior 12 months. |
| P7 | Period over period (related metric Orders) | Orders in October 2026 were **2,094**, **down 15.1%** from October 2025. |
| P8 | Unusual change (related metric Return Rate) | Return Rate spiked to **17.4%** in January 2026, more than double the 2026 average of 8.0%. |

## Part 2: Tableau Agent-style calculation suggestions (4)

Each block shows the prompt a Meridian analyst typed and the calculation plus explanation the assistant returned. Fields use the Module 2 names (`[Line Total]`, `[Line Cost]`, `[Order ID]`, `[Order Date]`, `[Channel]`, `[Category]`).

### A1: prompt "Create a rolling 12-month revenue calculation"

```text
// Rolling 12-Month Revenue
WINDOW_SUM(SUM([Line Total]), -12, 0)
```

> *Assistant explanation:* "This table calculation sums revenue over a sliding window of the current month and the 12 months before it, giving a rolling 12-month total. Set Compute Using to Month of Order Date."

### A2: prompt "Share of total revenue by category for 2025"

```text
// Category Share of Total
SUM([Line Total]) / TOTAL(SUM([Line Total]))
```

> *Assistant explanation:* "Divides each category's revenue by the total across all categories in the view. With Order Date filtered to 2025 and Compute Using set to Table (down), the shares sum to 100%."

### A3: prompt "Margin percentage"

```text
// Margin %
AVG(([Line Total] - [Line Cost]) / [Line Total])
```

> *Assistant explanation:* "Calculates the margin ratio for each order line and averages it, giving the overall margin percentage."

### A4: prompt "Online share of revenue"

```text
// Online Share %
COUNTD(IF [Channel] = "Online" THEN [Order ID] END) / COUNTD([Order ID])
```

> *Assistant explanation:* "Counts distinct online orders and divides by all distinct orders, giving the online channel's share of revenue."

---

Record your verdicts in the validation log table in `lab.md` (Part B for P1–P8, Part C for A1–A4). The planted-error count is in the lab's Checkpoint B and Checkpoint C.
