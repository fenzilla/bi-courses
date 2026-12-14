// Part E — recursion with the @ scoping operator. Blank query named Recursion_Demo (Enable load off).
let
    fnFactorial = (n as number) as number =>
        if n <= 1 then 1 else n * @fnFactorial(n - 1),

    fnMonthStarts = (start as date, finish as date) as list =>
        if start > finish then {}
        else {start} & @fnMonthStarts(Date.AddMonths(start, 1), finish),

    Result = [
        Fact5       = fnFactorial(5),                                   // 120
        Months2026  = fnMonthStarts(#date(2026, 1, 1), #date(2026, 10, 1)),  // 10 dates
        MonthCount  = List.Count(Months2026),
        // The same list without recursion: this is what you would write for thousands of items
        Months_Gen  = List.Generate(() => #date(2026, 1, 1), each _ <= #date(2026, 10, 1),
                                    each Date.AddMonths(_, 1))
    ]
in
    Result
