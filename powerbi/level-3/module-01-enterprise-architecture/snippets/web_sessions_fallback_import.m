// Part A, FALLBACK (no DirectQuery-capable database available).
// Home -> Get data -> Text/CSV -> web_sessions.csv -> Transform data, then
// Advanced Editor, paste, fix the path. This table is IMPORT; Power BI
// cannot DirectQuery a CSV, so Part B's "Manage aggregations" dialog will
// not accept it as a detail table. Follow the "Fallback" boxes in the lab.
let
    Source = Csv.Document(
        File.Contents("C:\bi-courses\shared-data\data\L3-enterprise\web_sessions.csv"),
        [Delimiter = ",", Columns = 11, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(
        Headers,
        {
            {"SessionID", type text}, {"SessionStart", type datetime},
            {"CustomerID", type text}, {"Device", type text}, {"Channel", type text},
            {"LandingCategory", type text}, {"PagesViewed", Int64.Type},
            {"DurationSeconds", Int64.Type}, {"AddedToCart", type logical},
            {"Converted", type logical}, {"RevenueAttributed", type number}
        }
    ),
    // True/False -> 1/0 so SUM works the same way as against the database
    Flags = Table.TransformColumns(
        Typed,
        {{"AddedToCart", each if _ then 1 else 0, Int64.Type},
         {"Converted", each if _ then 1 else 0, Int64.Type}}
    ),
    AddDate = Table.AddColumn(Flags, "SessionDate", each Date.From([SessionStart]), type date),
    AddHour = Table.AddColumn(AddDate, "SessionHour", each Time.Hour([SessionStart]), Int64.Type),
    Blanks = Table.ReplaceValue(AddHour, "", null, Replacer.ReplaceValue, {"CustomerID"})
in
    Blanks
