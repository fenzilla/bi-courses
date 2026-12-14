// Lab 5, Part C helper: bulk fixes for the two "Error" rules that need judgement.
// Run after the BPA pass. Review every line it writes before you press Ctrl+S.

// 1. Format strings for visible measures that have none, chosen from the name.
foreach (var m in Model.AllMeasures.Where(m => !m.IsHidden && string.IsNullOrWhiteSpace(m.FormatString)))
{
    var n = m.Name.ToLower();
    if (n.Contains("%") || n.Contains("rate") || n.Contains("share") || n.Contains("attainment"))
        m.FormatString = "0.00 %";
    else if (n.Contains("count") || n.Contains("units") || n.Contains("lines") || n.Contains("rank") || n.Contains("customers"))
        m.FormatString = "#,0";
    else if (n.Contains("revenue") || n.Contains("margin") || n.Contains("cost") || n.Contains("refund") || n.Contains("amount") || n.Contains("value") || n.Contains("target"))
        m.FormatString = "\\$#,0.00;(\\$#,0.00);\\$#,0.00";
    else
        m.FormatString = "#,0.00";
    Output(m.Name + " -> " + m.FormatString);
}

// 2. Draft descriptions for visible measures that have none. A draft is better than
//    nothing for Copilot (Module 9) and for the measure dictionary; refine the wording later.
foreach (var m in Model.AllMeasures.Where(m => !m.IsHidden && string.IsNullOrWhiteSpace(m.Description)))
{
    var expr = m.Expression.Replace("\r", " ").Replace("\n", " ").Trim();
    while (expr.Contains("  ")) expr = expr.Replace("  ", " ");
    m.Description = m.Name + " (" + m.Table.Name + "). DAX: " + expr;
}

// 3. Numeric and date-part columns that still summarize by default.
foreach (var c in Model.AllColumns.Where(c => !c.IsHidden && c.SummarizeBy != AggregateFunction.None
         && (c.DataType == DataType.Int64 || c.DataType == DataType.Decimal || c.DataType == DataType.Double || c.DataType == DataType.DateTime)))
{
    c.SummarizeBy = AggregateFunction.None;
}

Info("Formats, draft descriptions and SummarizeBy fixed. Re-run the BPA (F10) to confirm zero errors, then Ctrl+S.");
