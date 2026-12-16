// Module 06 - Meridian date table in Power Query (M). Stretch goal.
// Create: Home -> Transform data -> Home -> New source -> Blank query,
// then Home -> Advanced Editor, replace everything with this, name the
// query Dates_M and right-click it -> clear Enable load.
// Meridian fiscal year starts 1 October: FY2026 = 2025-10-01 .. 2026-09-30.

let
    StartDate = #date(2022, 1, 1),
    EndDate = #date(2026, 12, 31),
    DayCount = Duration.Days(EndDate - StartDate) + 1,
    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    AsTable = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}),
    Typed = Table.TransformColumnTypes(AsTable, {{"Date", type date}}),
    Year = Table.AddColumn(Typed, "Year", each Date.Year([Date]), Int64.Type),
    Quarter = Table.AddColumn(Year, "Quarter", each "Q" & Text.From(Date.QuarterOfYear([Date])), type text),
    YearQuarter = Table.AddColumn(Quarter, "YearQuarter", each Text.From([Year]) & "-" & [Quarter], type text),
    MonthNumber = Table.AddColumn(YearQuarter, "MonthNumber", each Date.Month([Date]), Int64.Type),
    MonthName = Table.AddColumn(MonthNumber, "MonthName", each Date.MonthName([Date]), type text),
    MonthShort = Table.AddColumn(MonthName, "MonthShort", each Date.ToText([Date], "MMM"), type text),
    YearMonth = Table.AddColumn(MonthShort, "YearMonth", each Date.ToText([Date], "yyyy-MM"), type text),
    DayOfWeek = Table.AddColumn(YearMonth, "DayOfWeek", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),
    DayName = Table.AddColumn(DayOfWeek, "DayName", each Date.DayOfWeekName([Date]), type text),
    IsWeekend = Table.AddColumn(DayName, "IsWeekend", each [DayOfWeek] >= 6, type logical),
    FiscalYear = Table.AddColumn(IsWeekend, "FiscalYear", each if [MonthNumber] >= 10 then [Year] + 1 else [Year], Int64.Type),
    FiscalQuarter = Table.AddColumn(FiscalYear, "FiscalQuarter", each "FQ" & Text.From(Number.IntegerDivide(Number.Mod([MonthNumber] + 2, 12), 3) + 1), type text),
    FiscalYearLabel = Table.AddColumn(FiscalQuarter, "FiscalYearLabel", each "FY" & Text.From([FiscalYear]), type text)
in
    FiscalYearLabel
