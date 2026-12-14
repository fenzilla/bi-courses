# Meridian Pulse metrics specification

**Owner of this document:** <your name> · **Reviewed by:** Lena Okafor (Finance), Sam Kowalczyk (IT) · **Site:** <Tableau Cloud site name> · **Last validated:** <date>

Every Pulse metric definition Meridian publishes has one row in the table below and one detail block. A definition without a validation number is not approved. Validation numbers come from `shared-data/REFERENCE_NUMBERS.md` (including the Level 3 Module 6 appendix) or are computed by the same method and added there.

## Summary table

| Metric | Definition (measure, aggregation) | Published source | Grain (time dimension) | Definition filters | Adjustable filters | Goal and direction | Owner | Insight settings | Validation number (period, value, source) |
|---|---|---|---|---|---|---|---|---|---|
| Revenue | | | | | | | | | |
| Margin % | | | | | | | | | |
| Orders | | | | | | | | | |
| Online Share % | | | | | | | | | |
| Return Rate | | | | | | | | | |

## Detail blocks (one per metric)

### Revenue

- **Business question:** 
- **Measure and aggregation:** 
- **Calculation (advanced definition), if any:** 
- **Time dimension:** 
- **Definition filters (fixed):** 
- **Adjustable metric filters:** 
- **Goal:** value, direction (higher/lower is better), where the goal comes from and how it was computed
- **Number format:** 
- **Insight settings:** dimensions allowed for drivers; insight types enabled/disabled; why
- **Recommended to:** group(s)
- **Digest cadence:** 
- **Validation numbers:** at least two periods with values and the REFERENCE_NUMBERS row or method
- **Known caveats:** 
- **Review date:** 

### Margin %

(same headings)

### Orders

(same headings)

### Online Share %

(same headings)

### Return Rate

(same headings)

## Governance notes

- **Enablement:** which site settings are on (Pulse deployment scope, generative AI, Explain Data) and who approved
- **Data access:** confirm the certified source carries the Module 1 data policy / RLS and that insights were tested as a regional manager
- **Auditing:** where definition changes and digest sends are reviewed (Admin Insights / activity log) and how often
- **Cost:** licences required (Pulse: included in Cloud; Tableau Agent: Tableau+), who is in scope
- **Change control:** what happens when a field in the certified source is renamed
