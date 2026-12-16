// fnParseDate — Part B, step 14. Paste into a Blank Query (Home → Advanced Editor), rename the query fnParseDate.
// Tries three formats in order: ISO (2024-07-01), US slash (07/01/2024), day-Mon-year (01-Jul-2024).
// The last attempt is NOT wrapped in try, so an unrecognised value becomes a visible error cell.
(t as nullable text) as nullable date =>
let
    s = if t = null then null else Text.Trim(t),
    result =
        if s = null or s = "" then null
        else try Date.FromText(s, [Format = "yyyy-MM-dd", Culture = "en-US"])
        otherwise try Date.FromText(s, [Format = "MM/dd/yyyy", Culture = "en-US"])
        otherwise Date.FromText(s, [Format = "dd-MMM-yyyy", Culture = "en-US"])
in
    result
