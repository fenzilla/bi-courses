// Part A, Path 1 (SQL Server). Home -> Get data -> SQL Server, choose
// DirectQuery, then Transform data. This is what the query should look like
// after you select dbo.WebSessions. Keep the query to Source + Navigation
// (+ a folding-safe Removed Columns step if you drop columns).
let
    Source = Sql.Database("localhost\SQLEXPRESS", "Meridian"),   // your server
    WebSessions = Source{[Schema = "dbo", Item = "WebSessions"]}[Data]
in
    WebSessions

// Path 1b (Fabric Lakehouse SQL analytics endpoint). The connector is
// "SQL Server" or "SQL analytics endpoint" with the endpoint's server string
// from the Lakehouse's Settings -> SQL analytics endpoint. Same shape.
// If your table lacks SessionDate/SessionHour, add them in Power Query and
// check the folding indicator stays green:
//   Table.AddColumn(WebSessions, "SessionDate", each Date.From([SessionStart]), type date)
//   Table.AddColumn(..., "SessionHour", each Time.Hour([SessionStart]), Int64.Type)
