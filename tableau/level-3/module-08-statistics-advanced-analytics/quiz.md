# Module 08 knowledge check: Statistics and advanced analytics with TabPy

Answer all questions, then check the key at the bottom. Questions marked **[TDA]** are written in the style of the Tableau Certified Data Analyst exam (domains: Create calculations — table calculations; Explore and analyze data — apply analytics; Publish and manage content).

1. Which statement about `SCRIPT_REAL` is correct?
   - A. It is a row-level function evaluated by the data source
   - B. It is a table calculation; its arguments must be aggregates and the script runs once per partition
   - C. It runs inside Tableau's own Python interpreter, so no server is needed
   - D. Its result is stored in the extract on the next refresh

2. **[TDA]** A worksheet has Month (continuous, 58 values) on Columns and Category (7 values) on Color. A `SCRIPT_REAL` z-score uses `SUM([Line Total])` as `_arg1` with Compute Using at the default Table (across). What does Python receive?
   - A. Seven lists of 58 values, one call per category
   - B. One list of 58 values, categories summed together
   - C. One list of 406 values interleaving all categories and months
   - D. 406 lists of one value each

3. True or false: when you publish a workbook containing `SCRIPT_REAL` fields to Tableau Cloud, the TabPy connection details are saved inside the workbook.

4. In TabPy's configuration, which setting makes the server refuse inline scripts so that only deployed functions can run?
   - A. `TABPY_PWD_FILE`
   - B. `TABPY_TRANSFER_PROTOCOL`
   - C. `TABPY_EVALUATE_ENABLE = false`
   - D. `TABPY_PORT`

5. **[TDA]** You deploy `churn_score(recency, frequency, monetary)` and write `SCRIPT_REAL("return tabpy.query('churn_score', _arg1, _arg2, _arg3)['response']", AVG([Recency Days]), AVG([Frequency]), AVG([Monetary]))` on a sheet with Customer ID on Rows. Which Compute Using setting produces one request carrying all customers?
   - A. Compute Using → Customer ID
   - B. Compute Using → Specific Dimensions with Customer ID unticked
   - C. Compute Using → Cell
   - D. Any setting; the number of requests does not depend on Compute Using

6. Which of these is a reason to prefer a deployed function over an inline script in production?
   - A. Deployed functions can return more than one value per row
   - B. The code lives once on the server, versioned, and the server can refuse ad-hoc code
   - C. Inline scripts cannot use numpy
   - D. Deployed functions do not need an analytics extension connection

7. True or false: `MODEL_QUANTILE` can score customers with a logistic regression trained on last year's purchase history.

8. **Scenario.** Priya's churn dashboard will be opened by 150 account managers each morning, filtered by region, from a nightly-refreshed extract. Marcus suggests "just use the live SCRIPT_REAL version everywhere, it is always fresh." Which pattern do you recommend and why? (2–3 sentences)

9. In the Prep script step, what is the purpose of `get_output_schema()`?
   - A. It tells Prep which rows to send to TabPy
   - B. It declares the exact output columns and types so Prep can validate the step before running the flow
   - C. It trains the model on the first batch
   - D. It is optional documentation

10. **[TDA]** A churn model reports hold-out accuracy of 50.5%. The labelled customers are 52% churners. Which conclusion is correct?
    - A. The model is acceptable because accuracy is above 50%
    - B. The model is worse than always predicting "churn", which would score 52%; compare AUC and calibration before using it
    - C. Accuracy is irrelevant for classification models
    - D. The model needs a higher threshold to improve accuracy

11. **Scenario.** The lab's churn model reaches AUC 0.499. A colleague proposes hiding the metric and shipping the top-50 at-risk list because "the dashboard looks great and the numbers are between 0 and 1." What do you put on the dashboard and what do you tell Priya? (2–3 sentences)

12. Which of the following data-privacy controls does **not** reduce what reaches the TabPy server during live scoring?
    - A. Passing Customer ID rather than Customer Name and Email as arguments
    - B. Enabling TLS and username/password authentication on TabPy
    - C. Refreshing the extract more often
    - D. Setting `TABPY_EVALUATE_ENABLE = false` and deploying reviewed functions only

---

## Answer key

| # | Answer | Why |
|---|---|---|
| 1 | B | The four SCRIPT_ functions are table calculations evaluated after the query, on the partition's aggregated rows, with one call per partition and a same-length list back. |
| 2 | C | Table (across) makes the entire table one partition: 7 × 58 = 406 marks go in one list. Partition by Category (Specific Dimensions → Month only) to get seven calls of 58. |
| 3 | False | The connection is a Desktop setting or a site setting configured by an administrator; the site must have its own connection to a TabPy it can reach. |
| 4 | C | `TABPY_EVALUATE_ENABLE = false` disables the /evaluate endpoint used by inline scripts; `TABPY_PWD_FILE` enables authentication and `TABPY_TRANSFER_PROTOCOL` sets HTTPS. |
| 5 | A | Compute Using → Customer ID makes the whole table one partition addressed along Customer ID: one call with lists of 22,726. Unticking Customer ID partitions by it, giving one call per customer. |
| 6 | B | Deployed code is registered once with a name, description and version; with evaluate disabled, only deployed functions can run. The other options are false. |
| 7 | False | MODEL_QUANTILE fits linear, rf or gp models on the marks in the current view at render time; it cannot use a saved model or history outside the view. Use a deployed function via SCRIPT_REAL or MODEL_EXTENSION_REAL. |
| 8 | — | Model answer: recommend batch scoring in a Prep script step (or an upstream column) into a published, certified data source: with a nightly extract the live call is no fresher than the batch, it would pay a Python round trip on every filter click for 150 viewers, and the batch score becomes an ordinary field with lineage that can be extracted, filtered and used in Pulse. Keep the live SCRIPT_REAL view for Priya's what-if on the as-of date, calling the same deployed function so the two never disagree. |
| 9 | B | Prep calls `get_output_schema()` before the flow runs; the returned DataFrame's columns and types (prep_string, prep_int, prep_decimal, prep_bool) are a contract the scoring function must match exactly. |
| 10 | B | Accuracy must be read against the base rate; 50.5% is below the 52% majority baseline. AUC (0.499 in the lab) confirms the ranking is random. |
| 11 | — | Model answer: put the AUC (0.499), the base rate (52.0%) and the model description on a model card beside the score, and keep the scores labelled as pipeline validation. Tell Priya that on this data the model cannot rank customers better than chance, so a top-50 list would be fifty names chosen by noise and spend, and propose data that might carry signal (web sessions, returns, promo response) before anyone acts on a score. |
| 12 | C | Extract frequency changes how fresh the query is, not what the SCRIPT_ call sends. Minimal fields, TLS plus authentication, and disabling evaluate all reduce exposure. |
