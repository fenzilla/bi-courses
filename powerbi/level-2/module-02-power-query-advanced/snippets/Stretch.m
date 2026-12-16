// Stretch goal 1 — Table.Buffer / List.Buffer experiment.
// Query WebCustomers (disable load):
let
    Source = Sales,
    Web = Table.SelectRows(Source, each [StoreID] = "WEB"),
    Ids = List.Distinct(Web[CustomerID])
in
    Ids

// Query Stretch_NoBuffer (Reference Sales; disable load): custom column, unbuffered
= Table.AddColumn(Source, "IsWebCustomer", each List.Contains(WebCustomers, [CustomerID]), type logical)

// Query Stretch_Buffer (Reference Sales; disable load): buffer the list once, then the same column
let
    Source = Sales,
    Buffered = List.Buffer(WebCustomers),
    Flag = Table.AddColumn(Source, "IsWebCustomer", each List.Contains(Buffered, [CustomerID]), type logical)
in
    Flag

// Stretch goal 2 — Formula.Firewall demo (needs Part F). Query TopStoreID (from a file source):
let
    Source = Csv.Document(File.Contents(DataFolder & "\stores.csv"), [Delimiter = ",", Encoding = 65001]),
    Headers = Table.PromoteHeaders(Source),
    FirstStore = Headers{0}[StoreID]
in
    FirstStore

// Then in Db_Sales (the ODBC query) add a filter step that uses it:
= Table.SelectRows(#"Navigation", each [StoreID] = TopStoreID)
// Expect: Formula.Firewall: Query 'Db_Sales' (step 'Filtered Rows') references other queries or steps,
// so it may not directly access a data source. Please rebuild this data combination.
// Fix: File → Options and settings → Data source settings → select each source → Edit Permissions →
// Privacy Level = Organizational for both the file folder and the ODBC source; then Refresh Preview.

// Stretch goal 3 — fnCleanText with an acronym list
(t as nullable text) as nullable text =>
let
    acronyms = {"PFD", "GPS", "UV"},
    base = if t = null then null else Text.Proper(Text.Trim(Text.Clean(t))),
    fixed = if base = null then null
            else List.Accumulate(acronyms, base, (state, a) => Text.Replace(state, Text.Proper(a), a))
in
    fixed
