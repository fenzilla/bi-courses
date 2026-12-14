// Part D, step 3 — the StoreEvents query that calls the function (loads to the model).
let
    Source = fnGetPages("C:\Users\<you>\Documents\bi-courses\powerbi\level-3\module-03-incremental-refresh-advanced-m\snippets\api_sim\")
in
    Source

// The version that BREAKS scheduled refresh (do not use; shown for the comparison in step 32):
//   Json.Document(Web.Contents("https://api.example.com/events?page=" & Text.From(n)))
