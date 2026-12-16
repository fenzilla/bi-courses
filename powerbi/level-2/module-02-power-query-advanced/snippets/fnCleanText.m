// fnCleanText — Part A, step 3. Paste into a Blank Query (Home → Advanced Editor), then rename the query fnCleanText.
// Short form: clean control characters, trim ends, proper-case each word. Null in, null out.
(t as nullable text) as nullable text =>
    if t = null then null else Text.Proper(Text.Trim(Text.Clean(t)))
