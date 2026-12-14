// Lab 9, Part A: real descriptions for the 12 core measures, plus synonym notes.
// Tabular Editor 2 (free): open the model from Desktop's External tools tab,
// Advanced Scripting tab, paste, F5 (Run), then Ctrl+S to save back to Desktop.
//
// Why: Copilot reasons over metadata. A description that states what the number
// means, its grain, its unit and its trap is the single biggest lever on answer
// quality. Module 5's draft script copied the DAX into the description; this
// script replaces those drafts with business descriptions.
//
// Expected output: "12 descriptions set, 0 missing" (or a list of measures it
// could not find, if you renamed any).

var descriptions = new Dictionary<string, string>
{
    ["Total Revenue"] =
        "Net revenue in USD. Sum of Sales[LineTotal] = Quantity x UnitPrice x (1 - Discount). " +
        "Order-line grain, filtered by OrderDate. Excludes returns and refunds. " +
        "Synonyms: sales, turnover, income.",
    ["Total Cost"] =
        "Cost of goods sold in USD. Sum of Sales[LineCost] = Quantity x UnitCost. " +
        "Does not include shipping, labour or refunds.",
    ["Gross Margin"] =
        "Gross margin in USD = Total Revenue - Total Cost. Before returns and operating costs.",
    ["Margin %"] =
        "Gross Margin as a share of Total Revenue (0 to 1, shown as a percentage). " +
        "Company average 46.02%. Use for profitability questions; not the same as markup.",
    ["Units Sold"] =
        "Units sold = sum of Sales[Quantity]. Not reduced by returns.",
    ["Order Count"] =
        "Number of distinct orders (DISTINCTCOUNT of Sales[OrderID]). One order has 1-4 lines. " +
        "Synonyms: transactions, number of orders, baskets.",
    ["Line Count"] =
        "Number of order lines (rows in Sales). Denominator of Return Rate %. " +
        "Not the number of orders; see Order Count.",
    ["Customer Count"] =
        "Distinct customers who placed at least one order in the filter context " +
        "(DISTINCTCOUNT of Sales[CustomerID]). 22,726 of 24,000 customers have ever ordered.",
    ["Average Order Value"] =
        "Average order value in USD = Total Revenue / Order Count. Order grain, not line grain.",
    ["Lines per Order"] =
        "Average number of order lines per order = Line Count / Order Count (about 1.56).",
    ["Average Discount"] =
        "Unweighted average of Sales[Discount] over order lines (0 to 0.30). " +
        "Not weighted by value; for a value-weighted figure use Discount % of gross.",
    ["Revenue per Customer"] =
        "Total Revenue / Customer Count, in USD. Uses customers who purchased in the filter context."
};

int set = 0; var missing = new List<string>();
foreach (var kv in descriptions)
{
    var m = Model.AllMeasures.FirstOrDefault(x => x.Name == kv.Key);
    if (m == null) { missing.Add(kv.Key); continue; }
    m.Description = kv.Value;
    set++;
}

// Synonyms cannot be set from a TE2 script (they live in the linguistic schema,
// not in the TOM measure object). Set them in Desktop, Model view -> select the
// object -> Properties -> Synonyms:
//   Total Revenue : sales, turnover, income
//   Order Count   : transactions, number of orders
//   Stores (table): shops, locations, branches
// Tabular Editor 3 users can edit them under the Linguistic Schema node.

Info(set + " descriptions set, " + missing.Count + " missing" +
     (missing.Count > 0 ? ": " + string.Join(", ", missing) : "") +
     ". Press Ctrl+S to save to Desktop, then set the synonyms in Model view.");
