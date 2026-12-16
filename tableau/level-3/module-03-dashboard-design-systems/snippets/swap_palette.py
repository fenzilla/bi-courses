"""Stretch goal: swap a colour palette on every sheet of a COPY of a .twb file.

Safe edit class: value substitution on the `palette` attribute of <encoding type="palette"> elements,
plus embedding the Meridian palette definitions in the workbook's <preferences> block so the file
renders on Tableau Cloud without Preferences.tps. Nothing inside <datasources> or <zones> is touched.

Usage:
  python3 swap_palette.py input.twb output.twb --from "Tableau 20" --to "Meridian" --tps Preferences.tps

A .twbx is a zip: unzip it, run this on the .twb inside, re-zip, or File > Save As .twb first.
Always re-open the output in Tableau Desktop and check every sheet before trusting it.
"""
import argparse
import shutil
import xml.etree.ElementTree as ET


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--from", dest="old", default="Tableau 20")
    ap.add_argument("--to", dest="new", default="Meridian")
    ap.add_argument("--tps", help="Preferences.tps whose <color-palette> elements are embedded")
    args = ap.parse_args()
    if args.src == args.dst:
        raise SystemExit("Refusing to overwrite the source; write to a new file.")
    shutil.copyfile(args.src, args.dst + ".bak")

    tree = ET.parse(args.src)
    root = tree.getroot()
    changed = 0
    for enc in root.iter("encoding"):
        if enc.get("type") == "palette" and enc.get("palette") == args.old:
            enc.set("palette", args.new)
            changed += 1
    print(f"encodings switched from '{args.old}' to '{args.new}': {changed}")

    if args.tps:
        prefs = root.find("preferences")
        if prefs is None:
            prefs = ET.SubElement(root, "preferences")
        existing = {p.get("name") for p in prefs.findall("color-palette")}
        added = 0
        for pal in ET.parse(args.tps).getroot().iter("color-palette"):
            if pal.get("name") not in existing:
                prefs.append(pal)
                added += 1
        print(f"palette definitions embedded: {added}")

    tree.write(args.dst, encoding="utf-8", xml_declaration=True)
    print(f"wrote {args.dst}; backup of the source at {args.dst}.bak")


if __name__ == "__main__":
    main()
