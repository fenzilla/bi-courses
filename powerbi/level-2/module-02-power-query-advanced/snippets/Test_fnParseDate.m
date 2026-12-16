// Test_fnParseDate — Part B, step 15. A scratch query (disable load or delete it afterwards).
// Expected list: 2024-07-01, 2024-07-01, 2024-07-01, 1985-10-08, null, Error
let
    tests = {"2024-07-01", "07/01/2024", "01-Jul-2024", " 08-Oct-1985 ", null, "31/12/2025"},
    result = List.Transform(tests, fnParseDate)
in
    result
