// fnCleanText — Part A, step 12. Replace the whole query with this version to add a help card.
// Same behaviour as fnCleanText.m; the meta record fills Documentation fields shown in Invoke Custom Function.
let
    fn = (t as nullable text) as nullable text =>
        if t = null then null
        else Text.Proper(Text.Trim(Text.Clean(t))),
    doc = type function (t as nullable text) as nullable text
        meta [
            Documentation.Name = "fnCleanText",
            Documentation.Description = "Removes control characters, trims leading/trailing spaces and proper-cases each word. Returns null for null. Note: acronyms such as PFD become Pfd; fix them with a Replace Values step.",
            Documentation.Examples = {
                [ Description = "Basic clean", Code = "fnCleanText(""  pro pfd "")", Result = "Pro Pfd" ],
                [ Description = "Null passes through", Code = "fnCleanText(null)", Result = "null" ]
            }
        ]
in
    Value.ReplaceType(fn, doc)
