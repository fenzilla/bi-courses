# ADR-001: Storage architecture for the Meridian enterprise semantic model

**Status:** Proposed | Accepted | Superseded by ADR-___
**Date:** YYYY-MM-DD
**Deciders:** Sam Kowalczyk (IT / Data Platform), <you> (BI developer), Priya Natarajan (business owner for web data)
**Consulted:** Lena Okafor (Finance), Marcus Oyelaran (Retail Operations)

## Context

One paragraph. What is the system, who uses it, what forces are in play? State the facts that drive the decision with numbers: table sizes (Sales 169,502 rows; WebSessions 300,000 rows growing by about 12,000 a month), freshness required by each stakeholder, licence/capacity available (Pro, PPU, Fabric F-SKU or trial), the DAX features the model depends on (calculation groups, time intelligence, RLS), the number of report authors.

## Decision

One or two sentences in the active voice: "We will keep the Meridian star schema in Import mode, hold WebSessions in DirectQuery with an Import aggregation table at Date x Device x Channel grain, and set the Device and Channel dimensions to Dual."

## Options considered

| Option | Freshness | Model size | DAX / feature fit | Performance | Cost / licence | Operational risk |
|---|---|---|---|---|---|---|
| A. All Import (web sessions imported too) | | | | | | |
| B. Import star + DirectQuery WebSessions, no aggregation | | | | | | |
| C. Import star + DirectQuery WebSessions + Import aggregation (chosen) | | | | | | |
| D. Direct Lake on a Fabric lakehouse | | | | | | |
| E. DirectQuery everything | | | | | | |

Fill every cell with a short phrase, not a tick. Use the lab's measurements (DAX Studio hit vs miss timings, refresh duration, model size from VertiPaq Analyzer) as evidence.

## Consequences

- **Positive:** what gets better, for whom.
- **Negative / accepted trade-offs:** what gets worse or more complex, and why that is acceptable (for example: SessionID-level questions run against the source; the composite model needs a gateway for both sources; the aggregation table must be refreshed before the Import star).
- **Follow-ups:** what would make you revisit this (web sessions exceed N rows; the organisation adopts Fabric; Priya needs sub-hour freshness).

## Compliance / security notes

RLS still applies to every table. Note that the aggregation table is hidden and that DirectQuery misses expose the source to query load; name who owns the source credentials.
