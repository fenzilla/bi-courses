// fnNormalizeSales — Part C, step 24. Paste into a Blank Query, rename the query fnNormalizeSales.
// Requires fnParseDate to exist. Call it from Transform Sample File right after Promoted Headers:
//     = fnNormalizeSales(#"Promoted Headers")
// Renames legacy headers only when present, strips "$" and "," from LineTotal, parses ISO or US dates.
(t as table) as table =>
let
    names = Table.ColumnNames(t),
    map = {{"Order No", "OrderID"}, {"Qty", "Quantity"}, {"Net Amount", "LineTotal"}},
    present = List.Select(map, each List.Contains(names, _{0})),
    renamed = Table.RenameColumns(t, present),
    amount = Table.TransformColumns(renamed,
        {{"LineTotal", each Number.FromText(Text.Remove(_, {"$", ","}), "en-US")}}),
    dates = Table.TransformColumns(amount,
        {{"OrderDate", fnParseDate}, {"ShipDate", fnParseDate}})
in
    dates
