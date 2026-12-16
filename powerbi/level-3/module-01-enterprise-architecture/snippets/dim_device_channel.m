// Part B: two tiny dimension tables sourced from the SAME DirectQuery source,
// so that they can be set to DUAL storage mode. Reference WebSessions twice;
// name the queries WebDevice and WebChannel. Both fold to SELECT DISTINCT.
// (A DAX calculated table such as DISTINCT ( WebSessions[Device] ) would
// work for Import but can never be Dual, which is why we do it here.)

// ---- WebDevice (3 rows: Desktop, Mobile, Tablet)
let
    Source = WebSessions,
    Column = Table.SelectColumns(Source, {"Device"}),
    Distinct = Table.Distinct(Column)
in
    Distinct

// ---- WebChannel (6 rows: Direct, Email, Organic Search, Paid Search, Referral, Social)
let
    Source = WebSessions,
    Column = Table.SelectColumns(Source, {"Channel"}),
    Distinct = Table.Distinct(Column)
in
    Distinct
