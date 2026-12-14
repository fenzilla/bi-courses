// Part B: the aggregation table. Power Query: right-click the WebSessions
// query -> Reference, rename the new query WebSessions_Agg, open Advanced
// Editor and replace its body with this. Against SQL Server the Group By folds
// to a single GROUP BY statement (right-click the step -> View Native Query).
// Result: 11,858 rows (669 days x 3 devices x 6 channels, minus empty cells).
// After Close & Apply, set the table's storage mode to IMPORT in Model view
// (Properties -> Advanced -> Storage mode).
// DATA TYPES MUST MATCH THE DETAIL TABLE for Manage aggregations: SQL Server
// DECIMAL(12,2) arrives as Fixed decimal number, so Revenue is Currency.Type here.
// For the Lakehouse or CSV fallback (RevenueAttributed = Decimal Number) use
// "type number" instead.
let
    Source = WebSessions,
    Grouped = Table.Group(
        Source,
        {"SessionDate", "Device", "Channel"},
        {
            {"Sessions",  each Table.RowCount(_), Int64.Type},
            {"Converted", each List.Sum([Converted]), Int64.Type},
            {"Revenue",   each List.Sum([RevenueAttributed]), Currency.Type}
        }
    ),
    Typed = Table.TransformColumnTypes(Grouped, {{"SessionDate", type date}})
in
    Typed
