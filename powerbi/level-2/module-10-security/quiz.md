# Module 10 knowledge check: Security

Answer all questions, then check the key at the bottom. Questions marked **[PL-300]** are written in the style of the PL-300 exam (domain: *Manage and secure Power BI*; security is heavily tested).

1. **[PL-300]** You define a row-level security role "Region Manager" on a semantic model and publish it to a workspace. Sam, who is a **Member** of the workspace, opens the report and sees every region. What is the most likely reason?
   - A. The role has no filter expression
   - B. Workspace Admins, Members and Contributors are not subject to RLS
   - C. RLS is only enforced in Power BI Desktop
   - D. Sam has not been added to the role, so he sees everything by default

2. True or false: in Power BI Desktop, a user who opens the `.pbix` file can see all rows of every table regardless of the RLS roles defined in it.

3. Which DAX function should you use in a dynamic RLS filter to identify the signed-in user by their email address in the Power BI service?
   - A. `USERNAME()` only; `USERPRINCIPALNAME()` is not supported in roles
   - B. `USERPRINCIPALNAME()`
   - C. `CUSTOMDATA()`
   - D. `USEROBJECTID()`

4. **[PL-300]** A role filter is defined on the Stores table: `[Region] = "West"`. Stores has a one-to-many, single-direction relationship to Sales, and Employees has a many-to-one relationship to Stores (Employees is the many side). Which tables are filtered for a member of the role?
   - A. Stores only
   - B. Stores and Sales
   - C. Stores, Sales and Employees
   - D. Sales only

5. True or false: if a user belongs to two RLS roles, "West Only" and "Executive" (no filters), they see the intersection of both filters, i.e. only West.

6. **[PL-300]** You load a security table with columns Email and Region and leave it disconnected from the model. Which filter on Stores lets a user whose Region value is `All` see every store, and everyone else only their own regions?
   - A. `Stores[Region] = LOOKUPVALUE('Security'[Region], 'Security'[Email], USERPRINCIPALNAME())`
   - B. `VAR r = CALCULATETABLE(VALUES('Security'[Region]), 'Security'[Email] = USERPRINCIPALNAME()) RETURN IF("All" IN r, TRUE(), Stores[Region] IN r)`
   - C. `RELATED('Security'[Region]) = Stores[Region]`
   - D. `Stores[Region] IN VALUES('Security'[Region])`

7. A store manager must see their own store and the stores of everyone who reports to them. Which function tests whether an employee's `Path` string (`E0001|E0002|E0003|E0008`) contains a given EmployeeID?
   - A. `CONTAINSSTRING`
   - B. `PATHITEM`
   - C. `PATHCONTAINS`
   - D. `LOOKUPVALUE`

8. **[PL-300]** You need to hide the Customers[Email] column from regional managers so that it does not appear in the field list and cannot be exported, while executives can still use it. Which feature should you use?
   - A. Row-level security with a filter on Customers
   - B. Object-level security defined on the role with Tabular Editor or TMDL
   - C. Hide the column in Report view
   - D. A sensitivity label on the semantic model

9. True or false: when a Viewer exports a visual's data to Excel, or uses Analyze in Excel against the semantic model, the RLS roles they belong to are still applied.

10. **Scenario.** Marcus (VP Retail Operations) asks: "Can you just make the five regional managers Members of the workspace so they can see the report, and rely on the Region Manager role to limit them?" What do you tell him and what do you do instead? (2–3 sentences)

11. **[PL-300]** Which statement about RLS and DirectQuery is correct?
   - A. RLS cannot be used with DirectQuery tables
   - B. RLS filters are added to the queries sent to the source, and with single sign-on (SSO) the source can additionally apply its own security for the signed-in user
   - C. RLS on DirectQuery requires a bidirectional relationship on every table
   - D. With DirectQuery, workspace Viewers bypass RLS

12. **Scenario.** Sam says the regional report became noticeably slower after you added the "Store Manager" role, whose filter uses `FILTER(ALL(Employees), PATHCONTAINS(...))` on the Stores table. Explain why RLS can affect performance and name two ways to reduce the cost. (2–3 sentences)

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | RLS applies only to users with read access (Viewers and app consumers). Admin, Member and Contributor roles have edit permission on the semantic model and bypass RLS. Use "Test as role" to check. |
| 2 | True | Roles are metadata in the file; Desktop enforces them only when you use **View as**. Anyone holding the .pbix can see everything, so never distribute the file as a security measure. |
| 3 | B | `USERPRINCIPALNAME()` returns the user principal name (email) in both Desktop and the service. `USERNAME()` returns `DOMAIN\user` in Desktop. `CUSTOMDATA()` is for embedding scenarios. |
| 4 | C | Filters propagate from the one side to the many side along single-direction relationships. Stores is the one side of both Stores → Sales and Stores → Employees, so Sales and Employees are both filtered. (The reverse, filtering Employees to reach Stores, would not work without bidirectional security.) |
| 5 | False | Membership of multiple roles is a union (OR). A member of a no-filter role sees everything, whatever other roles they hold. |
| 6 | B | Only B handles the `All` case and users with multiple rows. A fails with multiple rows and ignores `All`; C needs a relationship that does not exist; D ignores the user. |
| 7 | C | `PATHCONTAINS(path, item)` returns TRUE if `item` is one of the pipe-separated IDs in `path`. `CONTAINSSTRING` would also match partial IDs such as E001 inside E0012. |
| 8 | B | Only object-level security removes the column from the model for the role. RLS filters rows, hiding is cosmetic, and a sensitivity label classifies and protects the whole item rather than one column. |
| 9 | True | Export to Excel/CSV, Analyze in Excel, Excel's "Get data from Power BI", live connections and paginated reports all respect RLS for the user. |
| 10 | — | Model answer: Members bypass RLS, so the role would do nothing for them. Keep the managers as Viewers (or publish an app and add them to the audience), add them or an Entra security group to the Region Manager role under the semantic model's **Security** page, and verify with **Test as role**. |
| 11 | B | RLS works on Import, DirectQuery and composite models; the DAX filter becomes part of the generated source query. SSO (Kerberos or Microsoft Entra ID via the gateway) forwards the user identity so the database can also enforce its own row security. |
| 12 | — | Model answer: an RLS filter is evaluated inside every query the role member runs, so an expensive filter expression (iterating a table with `FILTER(ALL(...))`, string functions such as `PATHCONTAINS`) is paid on every visual. Reduce it by filtering small dimension tables rather than facts, pre-computing the mapping (for example a user-to-store security table, or a materialised `ManagerID` list) so the role filter is a simple `IN`, keeping the security table small, and checking the plan in Performance Analyzer or DAX Studio while using View as. |

