# Module 05 knowledge check: Data modeling fundamentals

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the Microsoft PL-300 exam (Model the data: design and implement a data model).

1. In a Power BI model with no relationships, you place `Products[Category]` and `Sales[LineTotal]` in a table visual. What do you see?
   - A. An error saying the tables are not related
   - B. Seven category rows, each showing the grand total of LineTotal
   - C. Seven category rows with correct values, because Power BI matches column names
   - D. A single row with the grand total

2. Which of the following best describes a **fact** table?
   - A. A table with one row per thing, such as a product or a store
   - B. A table of events or transactions with numeric values to aggregate and foreign keys to other tables
   - C. A table that only contains dates
   - D. Any table with more than 100,000 rows

3. True or false: Meridian's `StoreBudget2026` table (one row per store per month, 480 rows) is a dimension table because it contains StoreID.

4. What is the **grain** of Meridian's `Sales` table?
   - A. One row per order
   - B. One row per product
   - C. One row per order line (one product on one order)
   - D. One row per day

5. **[PL-300]** You create a relationship between `Sales[ProductID]` (169,502 rows, values repeat) and `Products[ProductID]` (343 rows, values unique). Which cardinality should the relationship have?
   - A. One-to-one
   - B. Many-to-many
   - C. Many-to-one, with Sales on the many side
   - D. Many-to-one, with Products on the many side

6. **[PL-300]** A report has a slicer on `Dates[Year]`. The `Sales`→`Dates` relationship is many-to-one with cross-filter direction **Single**. A second visual lists `Products[ProductName]` with no measure. When the user selects 2025 in the slicer, what happens to the product list?
   - A. It shows only products sold in 2025
   - B. It is unchanged and shows all 343 products
   - C. It shows blank
   - D. It shows products sold in any year except 2025

7. True or false: Power BI allows more than one active relationship between the same two tables as long as they use different columns.

8. **[PL-300]** You need to relate `Sales[ShipDate]` to `Dates[Date]` in a model that already has an active `Sales[OrderDate]`→`Dates[Date]` relationship. Which approach should you take?
   - A. Set both relationships to cross-filter direction Both
   - B. Create the ShipDate relationship as inactive and activate it in a measure with USERELATIONSHIP when needed
   - C. Duplicate the Sales table and relate the copy on ShipDate
   - D. Change the existing relationship to many-to-many

9. Which statement about **autodetected relationships** is correct?
   - A. They are always correct because Power BI checks the data values
   - B. They are created from matching column names and types and must be reviewed in Manage relationships
   - C. They are created only for date columns
   - D. They cannot be deleted

10. You drag `Products[ProductID]` into a card visual and it shows "Sum of ProductID" with a large, meaningless total. Which model setting fixes this for every future visual?
    - A. Change the column's data type to Text
    - B. Set the column's Summarize by (default summarization) to None / Don't summarize
    - C. Hide the column in report view
    - D. Set the column's format to Whole number

11. A column chart by `Dates[MonthName]` shows April, August, December, February... in that order. Which setting fixes it?
    - A. Set MonthName's data category to Month
    - B. Set MonthName's Sort by column to MonthNumber
    - C. Change the relationship direction to Both
    - D. Replace MonthName with MonthShort

12. **Scenario.** Marcus wants a map of Meridian's 39 physical stores coloured by revenue. When you build it in a later module, Meridian Portland (S038, Maine) appears in Oregon, merged with the other Meridian Portland (S002). Which model change in Module 5 prevents this, and what else should you set on the same table? (2–3 sentences)

13. **Scenario.** Tomás sends a 7-row CSV mapping each Category to a category manager and asks you to show the manager's name next to each category in reports. Should you load it as a dimension table related to Products, or merge it into Products in Power Query? Explain in terms of star vs snowflake. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | Without a relationship, no filter reaches Sales, so each category row sums all 169,502 lines: $50,613,219.96 seven times. Power BI gives no error. |
| 2 | B | Facts record events with aggregatable numbers and foreign keys; dimensions have one row per thing. Row count and date content are not the definition. |
| 3 | False | It records a measurable amount per store per month, so it is a fact at the store-month grain. Having a foreign key (StoreID) is exactly what facts do. |
| 4 | C | Each Sales row is one order line (OrderLineID is unique); orders repeat across 1–4 lines. 169,502 lines, 108,695 orders. |
| 5 | C | ProductID repeats in Sales and is unique in Products, so Sales is the many side and Products the one side. |
| 6 | B | Single direction sends the filter from Dates (one) into Sales (many) and stops; it cannot travel from Sales back out to Products. |
| 7 | False | Only one active relationship is allowed between two tables; any second one is inactive (dashed line). |
| 8 | B | The standard role-playing-date pattern: an inactive relationship activated per measure with USERELATIONSHIP (Module 6). Both direction and many-to-many do not solve the one-active-path rule. |
| 9 | B | Autodetect guesses from names and types; it can be wrong or miss columns with different names (OrderDate vs Date). Review and delete freely. |
| 10 | B | Default summarization set to None stops numeric IDs summing in every visual. Changing type or hiding are workarounds; format does not affect aggregation. |
| 11 | B | Sort by column orders a text column by a numeric helper with exactly one value per name. Data category and direction do not affect sort order. |
| 12 | — | Model answer: set Stores[City] to data category City (and State to State or Province, Country to Country) so the map disambiguates Portland, OR from Portland, ME. Also set Latitude and Longitude to their categories and to Summarize by None so the map can plot exact coordinates and never adds them up. |
| 13 | — | Model answer: merge it into Products in Power Query. A separate 7-row table related to Products would create a snowflake (Sales → Products → CategoryManager), adding a hop to every filter for a single column. Flattening small lookups into the dimension keeps the star schema that Power BI is designed for, which is exactly what Module 4 did with CategoryManager and why Module 5 disables its load. |
