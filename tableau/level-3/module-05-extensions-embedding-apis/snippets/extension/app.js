// Selection Summary — a minimal Tableau dashboard extension.
// Listens for mark selection on the worksheet named "Category bar" and shows
// how many marks are selected and the sum of SUM(Line Total) across them.

const SHEET = "Category bar";          // exact worksheet name in the dashboard
const REV = "SUM(Line Total)";         // the pill text of the measure

const $ = (id) => document.getElementById(id);
const money = (n) => n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

async function summarize(marks) {
  // marks.data is one DataTable per worksheet; we listen on one sheet, so [0].
  const table = marks.data[0];
  if (!table || table.data.length === 0) {
    $("count").textContent = "0";
    $("sum").textContent = "0.00";
    $("status").textContent = "Nothing selected. Ctrl-click bars to select.";
    return;
  }
  const i = table.columns.findIndex((c) => c.fieldName === REV);
  if (i < 0) {
    $("status").textContent = `Column "${REV}" not found. Columns: ` +
      table.columns.map((c) => c.fieldName).join(", ");
    return;
  }
  // Each cell is a DataValue: { value, formattedValue, nativeValue }.
  const sum = table.data.reduce((acc, row) => acc + Number(row[i].value), 0);
  $("count").textContent = String(table.data.length);
  $("sum").textContent = money(sum);
  $("status").textContent = `Updated ${new Date().toLocaleTimeString()}`;
}

tableau.extensions.initializeAsync().then(async () => {
  const dashboard = tableau.extensions.dashboardContent.dashboard;
  const ws = dashboard.worksheets.find((w) => w.name === SHEET);
  if (!ws) {
    $("status").textContent = `No worksheet named "${SHEET}" on this dashboard. Sheets: ` +
      dashboard.worksheets.map((w) => w.name).join(", ");
    return;
  }
  // Show the current selection right away, then follow changes.
  summarize(await ws.getSelectedMarksAsync());
  ws.addEventListener(tableau.TableauEventType.MarkSelectionChanged, async (event) => {
    summarize(await event.getMarksAsync());
  });
  $("status").textContent = `Listening to "${SHEET}". Select some bars.`;
}).catch((err) => {
  $("status").textContent = "initializeAsync failed: " + err;
});
