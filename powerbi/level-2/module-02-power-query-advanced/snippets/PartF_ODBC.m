// Part F (optional), step 40. ODBC connection string for the SQLite driver (no DSN needed).
// Enter it under Advanced options → Connection string in the ODBC dialog. Replace the path with yours.
Driver={SQLite3 ODBC Driver};Database=C:\Users\<you>\Documents\bi-courses\shared-data\data\database\meridian.db

// What the Source step looks like afterwards (Power Query writes this for you):
// = Odbc.DataSource("Driver={SQLite3 ODBC Driver};Database=C:\...\meridian.db", [HierarchicalNavigation=true])
