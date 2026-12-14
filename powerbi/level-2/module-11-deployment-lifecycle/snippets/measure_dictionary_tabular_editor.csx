// Lab 11 stretch: Tabular Editor 2 (free) C# script.
// Connect: File > Open > From DB, server = powerbi://api.powerbi.com/v1.0/myorg/Meridian Analytics (Prod)
// (XMLA endpoint; needs the workspace on Fabric/Premium/PPU capacity. Read-only is enough.)
// Then: Advanced Scripting tab, paste, run. Writes MEASURES.md next to your Documents folder.

var sb = new System.Text.StringBuilder();
sb.AppendLine("# Measure dictionary (" + Model.Database.Name + ")");
sb.AppendLine();
sb.AppendLine("| Table | Folder | Measure | Expression | Description |");
sb.AppendLine("|---|---|---|---|---|");
foreach (var m in Model.AllMeasures.OrderBy(m => m.Table.Name).ThenBy(m => m.DisplayFolder).ThenBy(m => m.Name))
{
    var expr = m.Expression.Replace("\r", " ").Replace("\n", " ").Replace("|", "\\|");
    var desc = (m.Description ?? "").Replace("|", "\\|");
    sb.AppendLine("| " + m.Table.Name + " | " + m.DisplayFolder + " | " + m.Name + " | `" + expr + "` | " + desc + " |");
}
var path = System.IO.Path.Combine(
    Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments), "MEASURES.md");
System.IO.File.WriteAllText(path, sb.ToString());
Info("Wrote " + Model.AllMeasures.Count() + " measures to " + path);
