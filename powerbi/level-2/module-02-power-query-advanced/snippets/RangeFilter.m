// Part D, step 32. Add as a new step at the end of the Sales query (click fx in the formula bar).
// Replace #"Changed Type" with the name of your current last step, as the formula bar shows it.
// Half-open interval: >= RangeStart and < RangeEnd. Date.From converts the Date/Time parameters to Date
// because Sales[OrderDate] is a Date column and M will not compare Date with DateTime directly.
= Table.SelectRows(#"Changed Type", each [OrderDate] >= Date.From(RangeStart) and [OrderDate] < Date.From(RangeEnd))
