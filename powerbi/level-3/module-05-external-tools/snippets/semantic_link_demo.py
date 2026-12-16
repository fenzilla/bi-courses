# Lab 5 stretch: semantic-link (sempy) in a Fabric notebook.
# Requires: a Fabric workspace on capacity that holds the published Meridian-L3-M05 model.
# Students without Fabric: read this file as a dry run; expected output is in the comments.

# Cell 1: install the community library (sempy itself is pre-installed in Fabric notebooks)
# %pip install semantic-link-labs

# Cell 2: list measures
import sempy.fabric as fabric

DATASET = "Meridian-L3-M05"
WORKSPACE = "Meridian Analytics (Dev)"

measures = fabric.list_measures(DATASET, workspace=WORKSPACE)
print(len(measures))                       # about 45 after Part B (27+ base measures + 18 variants)
display(measures[["Table Name", "Measure Name", "Format String", "Display Folder"]]
        .query("`Display Folder`.str.startswith('Time variants')", engine="python"))

# Cell 3: evaluate a measure by year (no DAX written)
by_year = fabric.evaluate_measure(
    DATASET,
    measure=["Total Revenue", "Total Revenue YoY %", "Units Sold YoY %"],
    groupby_columns=["Dates[Year]"],
    workspace=WORKSPACE,
)
display(by_year.sort_values("Dates[Year]"))
# Expected 2025 row: 11,815,659.61 | 0.1290 | 0.1164

# Cell 4: the same with a DAX query (any query DAX Studio can run)
df = fabric.evaluate_dax(
    DATASET,
    """
    EVALUATE
    SUMMARIZECOLUMNS (
        Stores[Region],
        "Revenue", [Total Revenue]
    )
    ORDER BY [Revenue] DESC
    """,
    workspace=WORKSPACE,
)
display(df)   # Online 21,886,208.83 first; Mountain 4,652,022.13 last

# Cell 5: Best Practice Analyzer from the notebook (semantic-link-labs)
import sempy_labs as labs

bpa = labs.run_model_bpa(dataset=DATASET, workspace=WORKSPACE, return_dataframe=True)
display(bpa.groupby(["Severity", "Rule Name"]).size().reset_index(name="Count")
          .sort_values(["Severity", "Count"], ascending=[True, False]))
# After Part C there should be no rows with Severity "Error" for the formatting,
# description and summarize-by rules. Warnings about relationship key types remain.

# Cell 6 (optional): VertiPaq Analyzer statistics without DAX Studio
stats = labs.vertipaq_analyzer(dataset=DATASET, workspace=WORKSPACE, export="table")
# Writes the statistics to Delta tables in the attached lakehouse; read them with spark.read.table(...)
