// Part D, step 2 — the same function against a real paged JSON API.
// Only fnGetPage changes. The base URL is a constant; everything that varies is in the options
// record, so the service can validate the data source and scheduled refresh works.
// (api.example.com does not exist: this query is for reading and for the side-by-side comparison.
//  Leave Enable load unticked.)
let
    fnGetPagesWeb = () as table =>
        let
            fnGetPage = (n as number) as nullable record =>
                try Json.Document(Web.Contents(
                        "https://api.example.com",
                        [ RelativePath = "events",
                          Query = [ page = Text.From(n), page_size = "20" ],
                          Headers = [ Accept = "application/json" ] ]))
                otherwise null,
            schema = {"EventID", "StoreID", "StoreName", "EventDate", "EventType", "Attendees", "Cost"},
            pages = List.Generate(
                () => [n = 1, body = fnGetPage(1)],
                each [body] <> null and List.Count([body][data]) > 0,
                each [n = [n] + 1, body = fnGetPage([n] + 1)],
                each Table.SelectColumns(Table.FromRecords([body][data]), schema, MissingField.UseNull)),
            combined = Table.Combine(pages),
            typed = Table.TransformColumnTypes(combined, {
                {"EventID", type text}, {"StoreID", type text}, {"StoreName", type text},
                {"EventDate", type date}, {"EventType", type text},
                {"Attendees", Int64.Type}, {"Cost", Currency.Type}})
        in
            typed
in
    fnGetPagesWeb
