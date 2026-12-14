# Copilot outputs to review (Lab 9, Parts B and C)

These are eight measures and one report-page description in the style Copilot produces in the DAX query view and the Copilot pane, captured for students who do not have Copilot capacity. Everyone reviews them, with or without capacity. **Three of the eight measures are wrong.** Do not read the answer key in `lab.md` until you have written down which three and why.

Review each one in this order: (1) do all columns and measures exist in the Meridian model? (2) evaluate it for 2025 and compare to `REFERENCE_NUMBERS.md`; (3) look at the total row; (4) add a second dimension or a month; (5) read the DAX.

Model facts you may need: `Returns` relates to `Dates` on `ReturnDate` and to `Sales` on `OrderLineID`. `Customers[First Order Year]` exists if you did Module 4 (otherwise Part B creates it). Meridian's ABC thresholds are 70% and 90% of revenue.

---

## Measure 1: Category Revenue Share %

> *Copilot:* "This measure divides the revenue of the current category by the revenue of all categories, keeping any other filters such as year."

```dax
Category Revenue Share % =
DIVIDE (
    [Total Revenue],
    CALCULATE ( [Total Revenue], REMOVEFILTERS ( Products[Category] ) )
)
```

## Measure 2: Revenue YoY %

> *Copilot:* "Year-over-year growth: current revenue minus the same period last year, as a percentage."

```dax
Revenue YoY % =
DIVIDE (
    [Total Revenue]
        - CALCULATE ( [Total Revenue], DATEADD ( Dates[Date], -1, YEAR ) ),
    CALCULATE ( [Total Revenue], ALL ( Dates ) )
)
```

## Measure 3: New Customers (Cohort)

> *Copilot:* "Counts the customers in each cohort year. Put Dates[Year] on the rows to see the size of each cohort."

```dax
New Customers (Cohort) =
DISTINCTCOUNT ( Sales[CustomerID] )
```

## Measure 4: Return Rate %

> *Copilot:* "The share of order lines that were returned."

```dax
Return Rate % =
DIVIDE ( COUNTROWS ( Returns ), COUNTROWS ( Sales ) )
```

## Measure 5: ABC Class (Dynamic)

> *Copilot:* "Classifies each product A, B or C by its cumulative share of revenue, using the standard thresholds."

```dax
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
        SWITCH ( TRUE (), _share <= 0.80, "A", _share <= 0.95, "B", "C" ) )
```

## Measure 6: Average Refund

> *Copilot:* "The average refund amount per return."

```dax
Average Refund =
AVERAGE ( Returns[RefundAmount] )
```

## Measure 7: Online Revenue %

> *Copilot:* "Share of revenue from the online channel."

```dax
Online Revenue % =
DIVIDE (
    CALCULATE ( [Total Revenue], Stores[Channel] = "Online" ),
    [Total Revenue]
)
```

## Measure 8: Resellable Return %

> *Copilot:* "Share of returned items that came back in resellable condition."

```dax
Resellable Return % =
DIVIDE (
    CALCULATE ( COUNTROWS ( Returns ), Returns[Condition] = "Resellable" ),
    COUNTROWS ( Returns )
)
```

---

## Generated report page: "Returns overview"

> *Copilot, in the Copilot pane, after the prompt "Create a report page about returns: by category, by reason, over time, and refund amounts":*
>
> I created a page called **Returns Overview** with the following visuals:
>
> 1. **Card:** Count of ReturnID
> 2. **Card:** Sum of RefundAmount
> 3. **Card:** Average of RefundAmount
> 4. **Card:** Count of OrderLineID (Sales)
> 5. **Pie chart:** Count of ReturnID by Reason
> 6. **Donut chart:** Sum of RefundAmount by Condition
> 7. **Stacked column chart:** Count of ReturnID by Category and Reason
> 8. **Line chart:** Sum of RefundAmount by ReturnDate (daily)
> 9. **Line and clustered column chart:** Count of ReturnID and Sum of RefundAmount by Year
> 10. **Table:** ProductName, Count of ReturnID, Sum of RefundAmount, Sum of ReturnQuantity (all 343 products)
>
> The page uses the default theme. Titles follow the pattern "*Aggregation* of *Field* by *Field*". No slicers were added. The line chart's value axis starts at 120 to emphasise variation.

Use the Level 1 Module 10 checklist to critique this page in Part C before you rebuild it.
