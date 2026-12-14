#!/usr/bin/env python3
"""Repository inventory and sanity check. Run: python3 tools/check_repo.py"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems, rows = [], []
courses = [("powerbi", 3), ("tableau", 3)]
def module_dirs():
    for course, levels in courses:
        if levels:
            for lv in range(1, levels + 1):
                base = os.path.join(ROOT, course, f"level-{lv}")
                for d in sorted(os.listdir(base)):
                    if d.startswith("module-"): yield course, lv, os.path.join(base, d)
        else:
            base = os.path.join(ROOT, course)
            for d in sorted(os.listdir(base)):
                if d.startswith("module-"): yield course, 1, os.path.join(base, d)
total_slides = 0
for course, lv, d in module_dirs():
    name = os.path.basename(d)
    files = set(os.listdir(d))
    is_capstone = "capstone" in name
    need = {"README.md", "deck.json"} | ({"project-brief.md", "rubric.md", "solution-walkthrough.md"} if is_capstone else {"lab.md", "quiz.md"})
    missing = need - files
    if missing: problems.append(f"{d}: missing {sorted(missing)}")
    pptx = [f for f in files if f.endswith("-slides.pptx")]
    if not pptx: problems.append(f"{d}: no rendered *-slides.pptx")
    if "deck.pptx" in files: problems.append(f"{d}: stray deck.pptx")
    try:
        spec = json.load(open(os.path.join(d, "deck.json")))
        n = sum(2 if s.get("type") == "quiz" and s.get("answer") is not None else 1 for s in spec["slides"])
        no_notes = [i for i, s in enumerate(spec["slides"]) if not s.get("notes")]
        if no_notes: problems.append(f"{d}: slides without notes {no_notes[:5]}")
        total_slides += n
    except Exception as e:
        problems.append(f"{d}: deck.json unreadable ({e})"); n = 0
    lab = os.path.join(d, "lab.md")
    if os.path.exists(lab):
        txt = open(lab, encoding="utf-8").read()
        for h in ["Checkpoint", "Troubleshooting", "Stretch", "Answer key"]:
            if h.lower() not in txt.lower(): problems.append(f"{d}/lab.md: no '{h}' section")
        if re.search(r"slides? \d+\s*[–-]\s*\d+", txt): problems.append(f"{d}/lab.md: numeric slide reference remains")
    quiz = os.path.join(d, "quiz.md")
    if os.path.exists(quiz) and "answer key" not in open(quiz, encoding="utf-8").read().lower():
        problems.append(f"{d}/quiz.md: no answer key")
    rows.append((course, lv, name, n, "capstone" if is_capstone else "module"))
print(f"{'course':17s} {'lvl':3s} {'module':48s} {'slides':>6s}")
for r in rows: print(f"{r[0]:17s} {r[1]:<3d} {r[2]:48s} {r[3]:>6d}")
print(f"\n{len(rows)} modules, {total_slides} rendered slides")
for c, _ in courses:
    print(f"  {c}: {sum(1 for r in rows if r[0]==c)} modules, {sum(r[3] for r in rows if r[0]==c)} slides")
if problems:
    print(f"\n{len(problems)} problems:"); [print("  -", p) for p in problems]; sys.exit(1)
print("\nno problems found")
