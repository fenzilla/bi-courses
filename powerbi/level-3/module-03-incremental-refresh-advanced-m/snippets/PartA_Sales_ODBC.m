// Part A — the whole Sales query, repointed from the sales_monthly folder to meridian.db over ODBC.
// Paste into Home → Advanced Editor on the existing Sales query (keep the query name "Sales" so
// relationships and measures survive). Replace the path with your own. Keep the Navigation step
// exactly as the Navigator generated it if it differs from the one below.
let
    Source = Odbc.DataSource(
        "Driver={SQLite3 ODBC Driver};Database=C:\Users\<you>\Documents\bi-courses\shared-data\data\database\meridian.db",
        [HierarchicalNavigation = true]),
    Navigation = Source{[Name = "Sales", Kind = "Table"]}[Data],
    // SQLite stores dates as ISO text ('2026-10-31'), so compare text with text: the filter folds to
    //   where "OrderDate" >= '2022-01-01' and "OrderDate" < '2026-12-31'
    // For a true date/datetime column you would write
    //   each [OrderDate] >= RangeStart and [OrderDate] < RangeEnd        (datetime column)
    //   each [OrderDate] >= DateTime.Date(RangeStart) and [OrderDate] < DateTime.Date(RangeEnd)  (date column)
    FilterRange = Table.SelectRows(Navigation,
        each [OrderDate] >= DateTime.ToText(RangeStart, "yyyy-MM-dd")
         and [OrderDate] <  DateTime.ToText(RangeEnd,   "yyyy-MM-dd")),
    // Types after the filter: even if the driver cannot fold the casts, only the partition's rows
    // have left the database at this point. ShipDate becomes Date/Time for Detect data changes.
    ChangedType = Table.TransformColumnTypes(FilterRange, {
        {"OrderDate", type date}, {"ShipDate", type datetime},
        {"ProductID", Int64.Type}, {"Quantity", Int64.Type},
        {"UnitPrice", type number}, {"Discount", type number},
        {"LineTotal", Currency.Type}, {"LineCost", Currency.Type}})
in
    ChangedType
