# Module 02 knowledge check: Getting data

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (Prepare the data: get data from different data sources).

1. In the Get data dialog, which category contains the Text/CSV, Excel Workbook and Folder connectors?
   - A. Database
   - B. File
   - C. Online services
   - D. Other

2. The Text/CSV dialog's **File Origin** drop-down controls which of the following?
   - A. The folder the file is read from
   - B. The character used to separate columns
   - C. The text encoding used to interpret the bytes in the file
   - D. Whether the first row becomes the column headers

3. True or false: by default, Power BI's data type detection for a CSV inspects every row of the file before deciding each column's type.

4. **[PL-300]** You connect to an Excel workbook. In the Navigator you see an item with a table icon named `tblStores` and an item with a worksheet icon named `Stores`. Which should you choose for the most reliable refresh, and why?
   - A. `Stores`, because sheets always include the header row
   - B. `tblStores`, because a formatted Excel table is a fixed, named block that ignores other content on the sheet
   - C. Either; they always return identical results
   - D. Neither; convert the workbook to CSV first

5. After **Folder → Combine & Transform Data**, which generated query should you edit to change how every file is processed before the files are stacked?
   - A. Transform File (the function)
   - B. Sample File
   - C. Transform Sample File
   - D. Parameter1

6. What does the `Source.Name` column added by Combine files contain?
   - A. The name of the folder
   - B. The name of the file each row came from
   - C. The name of the query
   - D. The name of the sample file for every row

7. True or false: in the Navigator, clicking **Load** and clicking **Transform data** apply different transformations to the data; **Load** skips Promoted Headers and Changed Type.

8. **[PL-300]** A report must show figures that are current to the second from a 2 TB SQL Server database that cannot be copied. Which storage mode fits?
   - A. Import
   - B. DirectQuery
   - C. Live connection to a published semantic model
   - D. Text/CSV export refreshed daily

9. Which of these is NOT something Refresh does for an Import-mode query?
   - A. Reconnects to the source using the stored path and credentials
   - B. Re-reads the source and re-applies every applied step in order
   - C. Reads only the rows added since the last refresh
   - D. Replaces the model's tables with the new results and recalculates visuals

10. Where do you repoint a query whose source folder has moved to a new drive, without editing the query's steps?
    - A. Home → Refresh
    - B. View → Model view
    - C. Home → Transform data (arrow) → Data source settings → Change Source…
    - D. File → Export

11. **Scenario.** Sam tells you the point-of-sale system will start dropping `sales_2026-11.csv` into `sales_monthly/` next week and asks what you must change in `Meridian-L1-M02.pbix` to include it. What do you tell him, and what one risk should you ask him about? (2–3 sentences)

12. **Scenario.** Lena receives an Excel workbook of margin adjustments from a colleague each quarter. Last quarter the colleague added a title row above the data and your query broke on refresh. Which connection choice would have avoided this, and what would you ask the colleague to do? (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | File-based connectors (Text/CSV, Excel Workbook, Folder, SharePoint folder, JSON, PDF) live under File. |
| 2 | C | File Origin is the encoding, e.g. 65001: Unicode (UTF-8); a wrong value shows as garbled characters, not as wrong columns. |
| 3 | False | The default is *Based on first 200 rows*; *Based on entire dataset* and *Do not detect data types* are the other options. |
| 4 | B | A formatted table has a fixed range and its own headers; a sheet returns its used range, so stray cells change the result. |
| 5 | C | Transform Sample File is the recipe; Power Query regenerates the Transform File function from it. Editing the function directly breaks the link. |
| 6 | B | Source.Name is the file name for each row, which gives lineage back to the monthly extract. |
| 7 | False | Both apply the same automatic steps; the only difference is whether the Power Query editor opens so you can see and adjust them first. |
| 8 | B | DirectQuery leaves the data in the database and queries it live; Import would need a copy, Live connection needs a published model, and a daily export is not current. |
| 9 | C | Import refresh re-reads the whole source every time; reading only new rows is incremental refresh, a Level 3 configuration, not the default. |
| 10 | C | Data source settings → Change Source… repoints the path once for the whole query. |
| 11 | — | Model answer: nothing in the file needs to change; the Folder connector reads every file in `sales_monthly/` on Refresh, so clicking Refresh (or the scheduled refresh in Module 11) picks up the new month and the card and chart update. The risk to raise is file hygiene and consistency: the new file must have the same columns and format as the others, and nothing else (a duplicate, a legacy-format file, a non-CSV) must be dropped into the folder, or the row count will be wrong or the refresh will error. |
| 12 | — | Model answer: connecting to a formatted Excel table (Ctrl+T) rather than the sheet would have survived a title row, because a table is a fixed named block and the Navigator reads exactly its rows and columns. Ask the colleague to format the data as a table (and keep its name stable), or to export the data as CSV so there is nothing on the page except the data. |
