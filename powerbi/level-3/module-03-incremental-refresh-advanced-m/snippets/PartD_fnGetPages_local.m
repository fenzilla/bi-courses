// Part D, step 1 — fnGetPages over the local simulation (snippets/api_sim/page_1.json … page_5.json).
// Create as a blank query named fnGetPages. Change the folder path to your own.
let
    fnGetPages = (folder as text) as table =>
        let
            fnGetPage = (n as number) as nullable record =>
                try Json.Document(File.Contents(folder & "page_" & Text.From(n) & ".json"))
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
    fnGetPages
