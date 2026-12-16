// Stretch goal: an aggregation table at Month x Store x Category grain (15,269 rows).
// Power Query: Home -> New source -> Blank query, Advanced Editor, paste, rename to Sales_Agg.
// Assumes queries named Sales and Products already exist in the file.
// (A Date x Store x Category grain gives 91,366 rows: only 1.9x smaller than Sales,
//  because Meridian stores sell few lines per category per day. Month grain is 11x smaller.)
let
    Source = Sales,
    MergeCategory = Table.NestedJoin(Source, {"ProductID"}, Products, {"ProductID"}, "Products", JoinKind.LeftOuter),
    ExpandCategory = Table.ExpandTableColumn(MergeCategory, "Products", {"Category"}, {"Category"}),
    AddMonth = Table.AddColumn(ExpandCategory, "MonthStart", each Date.StartOfMonth([OrderDate]), type date),
    Grouped = Table.Group(
        AddMonth,
        {"MonthStart", "StoreID", "Category"},
        {
            {"Revenue", each List.Sum([LineTotal]), type number},
            {"Cost", each List.Sum([LineCost]), type number},
            {"Units", each List.Sum([Quantity]), Int64.Type},
            {"Lines", each Table.RowCount(_), Int64.Type}
        }
    ),
    Typed = Table.TransformColumnTypes(Grouped, {{"Revenue", Currency.Type}, {"Cost", Currency.Type}})
in
    Typed
