# Module 01 knowledge check: The Tableau ecosystem

Answer all questions, then check the key at the bottom. Questions marked **[TDS]** are written in the style of the Tableau Desktop Specialist exam.

1. Which Tableau product is a free application that can connect only to file-based and a few web data sources and saves work only to a public online profile?
   - A. Tableau Desktop
   - B. Tableau Prep Builder
   - C. Tableau Public
   - D. Tableau Cloud

2. True or false: Tableau Server and Tableau Cloud offer essentially the same sharing platform; the difference is that Tableau Cloud is hosted by Salesforce while Tableau Server is installed on hardware your organisation controls.

3. **[TDS]** A user needs to view dashboards published to Tableau Cloud, filter them, subscribe to a weekly email and set a data-driven alert, but will never build or edit a view. Which licence role is the minimum that allows this?
   - A. Creator
   - B. Explorer
   - C. Viewer
   - D. Site Administrator

4. Which product is designed for visually cleaning, combining and reshaping data in a flow of steps before analysis?
   - A. Tableau Pulse
   - B. Tableau Prep Builder
   - C. Tableau Mobile
   - D. Tableau Server

5. **[TDS]** You open a workbook and want to see the sum of a measure as a single number in the view. Onto which part of the worksheet do you drag the measure?
   - A. The Filters shelf
   - B. The Pages shelf
   - C. The Text (Label) property on the Marks card
   - D. The Analytics pane

6. True or false: In the Data pane of a Tableau worksheet, dimensions are listed above a horizontal line and measures below it, grouped by table.

7. You drag `OrderDate` to the Columns shelf and `LineTotal` to the Rows shelf. The `OrderDate` pill is blue and reads `YEAR(OrderDate)`. What does Tableau draw by default?
   - A. A line chart over a continuous time axis
   - B. Five discrete year headers with a bar for each year
   - C. A text table with one row per order
   - D. A map

8. **[TDS]** Which file type contains the workbook definition **and** packages local file data, extracts and images into a single file that opens on another computer?
   - A. `.twb`
   - B. `.tds`
   - C. `.twbx`
   - D. `.hyper`

9. Which element of the worksheet suggests chart types that fit the fields you have selected in the Data pane?
   - A. The status bar
   - B. Show Me
   - C. The Pages shelf
   - D. The Data Source page

10. True or false: Tableau Public has no row limit on the data you can upload.

11. **Scenario.** Priya asks you to prototype an online-sales dashboard this week using Meridian's web analytics, which currently sits in a Snowflake database and contains customer email addresses. You only have Tableau Public installed. What is the problem, and what should you do? (2–3 sentences)

12. **Scenario.** Marcus opens your `Revenue by Year` sheet and sees a line chart; he wanted bars. You did not touch the Marks card. Explain in one or two sentences what most likely happened and how to fix it without changing the mark type.

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | C | Tableau Public is free, connects to files (and a few web sources such as Google Sheets), and saves only to your public.tableau.com profile. |
| 2 | True | Same platform, different hosting: Cloud is run by Salesforce, Server is installed and managed by your organisation. |
| 3 | C | Viewers interact, filter, subscribe, set alerts and comment, but cannot build; Explorer and Creator are more than needed. |
| 4 | B | Prep Builder is the visual data-preparation tool; Pulse is metrics, Mobile is viewing, Server is sharing. |
| 5 | C | Dropping a measure on Text (Label) on the Marks card produces a text table with the aggregated value. |
| 6 | True | Since 2020.2 the Data pane groups fields by table with dimensions above the line and measures below. |
| 7 | B | A blue (discrete) YEAR pill creates headers; with a measure on Rows, Automatic mark type draws bars. |
| 8 | C | A `.twbx` packaged workbook bundles the `.twb` with local data and extracts; `.twb` is only the XML definition, `.tds` is a data source, `.hyper` is an extract. |
| 9 | B | Show Me highlights the chart types that work with the selected fields and tells you what each needs. |
| 10 | False | Tableau Public limits each data source to 15 million rows and each account to 10 GB of storage. |
| 11 | — | Model answer: Tableau Public cannot connect to databases such as Snowflake, and everything saved to it is on the public internet, so customer emails must never go there. Ask Sam for a Tableau Desktop (Creator) licence or trial and build the prototype locally or on Meridian's Tableau Cloud site; in the meantime she could prototype with a synthetic file extract that contains no personal data. |
| 12 | — | Model answer: The `OrderDate` pill was switched to the continuous Year (green), which builds a time axis, and the Automatic mark type draws a line on a continuous axis. Right-click the pill and pick Year from the upper, discrete group; the pill turns blue, headers return and Automatic draws bars again. |
