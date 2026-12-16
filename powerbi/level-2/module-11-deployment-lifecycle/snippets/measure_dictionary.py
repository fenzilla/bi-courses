"""Lab 11 stretch (offline): generate a Markdown measure dictionary from TMDL files.

Usage (from the folder that contains Meridian-L2-M11.SemanticModel):
    python measure_dictionary.py Meridian-L2-M11.SemanticModel > MEASURES.md

Works with no Fabric access: it only reads definition/tables/*.tmdl.
Parses: measure name, expression (single- or multi-line), description, displayFolder, formatString.
"""
import re
import sys
from pathlib import Path

MEASURE_RE = re.compile(r"^\s*measure\s+(?P<name>'[^']+'|\S+)\s*=\s*(?P<expr>.*)$")
PROP_RE = re.compile(r"^\s*(?P<key>description|displayFolder|formatString|isHidden)\s*:\s*(?P<val>.*)$")


def parse_table(path: Path):
    """Yield dicts for each measure in one table .tmdl file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    table = path.stem
    i = 0
    while i < len(lines):
        m = MEASURE_RE.match(lines[i])
        if not m:
            i += 1
            continue
        name = m.group("name").strip("'")
        expr_lines = [m.group("expr").strip()]
        base_indent = len(lines[i]) - len(lines[i].lstrip())
        i += 1
        props = {}
        # A multi-line expression continues on lines indented deeper than the measure
        # until the first property line (key: value) or a line at the measure's indent.
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            indent = len(line) - len(line.lstrip())
            if indent <= base_indent:
                break
            p = PROP_RE.match(line)
            if p:
                props[p.group("key")] = p.group("val").strip()
            elif not re.match(r"^\s*\w+\s*:", line) and not props:
                expr_lines.append(line.strip())
            i += 1
        yield {
            "table": table,
            "name": name,
            "expression": " ".join(expr_lines).strip(),
            "description": props.get("description", ""),
            "folder": props.get("displayFolder", ""),
            "format": props.get("formatString", ""),
        }


def main(model_dir: str) -> None:
    tables_dir = Path(model_dir) / "definition" / "tables"
    rows = []
    for tmdl in sorted(tables_dir.glob("*.tmdl")):
        rows.extend(parse_table(tmdl))
    rows.sort(key=lambda r: (r["table"], r["folder"], r["name"]))
    print("# Measure dictionary\n")
    print(f"Generated from `{model_dir}` - {len(rows)} measures. Do not edit by hand; rerun the script.\n")
    print("| Table | Folder | Measure | Expression | Description |")
    print("|---|---|---|---|---|")
    for r in rows:
        expr = r["expression"].replace("|", "\\|")
        desc = r["description"].replace("|", "\\|")
        print(f"| {r['table']} | {r['folder']} | {r['name']} | `{expr}` | {desc} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: measure_dictionary.py <Name>.SemanticModel")
    main(sys.argv[1])
