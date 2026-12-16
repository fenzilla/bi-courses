#!/usr/bin/env python3
"""
Build the learner website (_site/) and the offline download bundles (_site/downloads/)
from the course files in this repository. Nothing in the course folders is changed.

    pip install markdown pymdown-extensions
    python3 tools/site/build.py            # writes _site/
    python3 -m http.server -d _site 8000   # preview at http://localhost:8000

Environment (optional): SITE_URL, REPO_URL. In GitHub Actions both are derived from
GITHUB_REPOSITORY automatically.
"""
import html, json, os, re, shutil, sys, zipfile
from pathlib import Path, PurePosixPath
import markdown
from pymdownx.superfences import fence_div_format

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "_site"
HERE = Path(__file__).resolve().parent
_gh = os.environ.get("GITHUB_REPOSITORY", "fenzilla/bi-courses")
_owner, _repo = _gh.split("/", 1)
SITE_URL = os.environ.get("SITE_URL", f"https://{_owner.lower()}.github.io/{_repo}/").rstrip("/") + "/"
REPO_URL = os.environ.get("REPO_URL", f"https://github.com/{_gh}").rstrip("/")
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")

COURSES = [
    ("powerbi", "Power BI", "Clean data with Power Query, model it, write DAX, build and publish interactive reports.",
     ["Foundations", "Analyst (PL-300)", "Advanced and Enterprise"]),
    ("tableau", "Tableau", "Connect and shape data, master calculations and LODs, design dashboards, stories and governed platforms.",
     ["Foundations (Desktop Specialist)", "Analyst (Certified Data Analyst)", "Advanced and Enterprise"]),
]
DATA_FOR_LEVEL = {1: ["L1-core"], 2: ["L1-core", "L2-analyst"], 3: ["L1-core", "L2-analyst", "L3-enterprise", "database"]}
PAGE_ORDER = ["lab", "quiz", "project-brief", "rubric", "solution-walkthrough", "practice-exam"]
PAGE_LABEL = {"lab": "Lab", "quiz": "Quiz", "project-brief": "Project brief", "rubric": "Rubric",
              "solution-walkthrough": "Solution walkthrough", "practice-exam": "Practice exam"}
HIDE_SECTIONS = {"quiz": r"answer key", "lab": r"answer key", "practice-exam": r"answer key|answers"}

# ----------------------------------------------------------------------------- catalogue
def h1_of(md_path):
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return md_path.parent.name

def clean_title(t):
    t = re.sub(r"^(Module|Lab)\s*\d+\s*[:—-]\s*", "", t)
    return t.replace("Level 1 capstone: ", "Capstone: ").replace("Level 2 capstone: ", "Capstone: ").replace("Level 3 capstone: ", "Capstone: ")

def catalogue():
    cat = []
    for slug, name, blurb, level_names in COURSES:
        levels = []
        for lv in (1, 2, 3):
            ldir = ROOT / slug / f"level-{lv}"
            mods = []
            for d in sorted(p for p in ldir.iterdir() if p.is_dir() and p.name.startswith("module-")):
                num = int(re.match(r"module-(\d+)", d.name).group(1))
                pages = [p for p in PAGE_ORDER if (d / f"{p}.md").exists()]
                pptx = next(iter(sorted(d.glob("*-slides.pptx"))), None)
                mods.append(dict(dir=d, num=num, slug=d.name, title=clean_title(h1_of(d / "README.md")),
                                 pages=pages, pptx=pptx, capstone="capstone" in d.name))
            levels.append(dict(num=lv, name=level_names[lv - 1], dir=ldir, modules=mods,
                               starter=(ldir / "starter" / "README.md").exists()))
        cat.append(dict(slug=slug, name=name, blurb=blurb, levels=levels))
    return cat

CAT = catalogue()

def out_path_for_md(src):
    """Repository markdown file -> site-relative output path (PurePosixPath)."""
    rel = PurePosixPath(src.relative_to(ROOT).as_posix())
    special = {"shared-data/DATA_DICTIONARY.md": "data/index.html",
               "shared-data/REFERENCE_NUMBERS.md": "data/reference-numbers.html"}
    if str(rel) in special:
        return PurePosixPath(special[str(rel)])
    if rel.parts[0] == "docs":
        return PurePosixPath("instructors") / (rel.stem.lower().replace("_", "-") + ".html")
    if rel.parts[0] in ("powerbi", "tableau"):
        return rel.parent / ("index.html" if rel.name == "README.md" else rel.stem.lower() + ".html")
    return None

def relhref(from_page, to_path):
    return os.path.relpath(str(to_path), str(PurePosixPath(from_page).parent)).replace(os.sep, "/")

# ----------------------------------------------------------------------------- markdown
MD_EXT = ["nl2br", "tables", "pymdownx.superfences", "sane_lists", "attr_list", "toc", "md_in_html"]

MARKER = re.compile(r"^(\d+[.)]|[-*+])[ ]+(?=\S)")

def reindent_lists(text):
    """GitHub nests content under a list item at the item's text column (3 spaces after "1. ",
    2 after "- "); Python-Markdown needs 4. Shift nested lines so both render the same."""
    out, col, fence = [], None, False
    for line in text.split("\n"):
        if line.startswith(("```", "~~~")):
            fence = not fence; col = None; out.append(line); continue
        if fence:
            out.append(line); continue
        m = MARKER.match(line)
        if m:
            col = len(m.group(0)); out.append(line); continue
        if not line.strip():
            out.append(line); continue
        ind = len(line) - len(line.lstrip(" "))
        if ind == 0:
            col = None; out.append(line); continue
        if col and col < 4 and ind >= col:
            line = " " * (4 - col) + line
        out.append(line)
    return "\n".join(out)

def render_md(text):
    text = reindent_lists(text)
    # python-markdown needs a blank line before lists/tables that follow a paragraph line
    text = re.sub(r"(?m)^(?!\s*[-*|>]|\s*\d+\.|\s*$)(.+)\n(?=\s*(?:[-*] |\d+\. |\|))", r"\1\n\n", text)
    md = markdown.Markdown(extensions=MD_EXT, extension_configs={"toc": {"permalink": False}, "pymdownx.superfences": {"disable_indented_code_blocks": True, "custom_fences": [{"name": "mermaid", "class": "mermaid", "format": fence_div_format}]}})
    return md.convert(text)

LINK_RE = re.compile(r'(href|src)="([^"]+)"')

def rewrite_links(body, src, page_out, resolver):
    def fix(m):
        attr, href = m.group(1), html.unescape(m.group(2))
        if re.match(r"^(https?:|mailto:|#|data:)", href):
            return m.group(0)
        path, _, frag = href.partition("#")
        target = (src.parent / path).resolve() if path else src
        new = resolver(target, page_out)
        if new is None:
            return m.group(0)
        return f'{attr}="{html.escape(new + ("#" + frag if frag else ""), quote=True)}"'
    return LINK_RE.sub(fix, body)

def collapse_sections(body, kind):
    pat = HIDE_SECTIONS.get(kind)
    if not pat:
        return body
    m = re.search(r'<h([12])[^>]*>([^<]*(?:' + pat + r')[^<]*)</h\1>', body, re.I)
    if not m:
        return body
    level = m.group(1)
    start = m.start()
    nxt = re.search(r'<h[1-%s][ >]' % level, body[m.end():])
    end = m.end() + nxt.start() if nxt else len(body)
    inner = body[m.end():end]
    return (body[:start] + f'<details class="answers"><summary>{m.group(2)} (click to reveal)</summary>'
            + inner + "</details>" + body[end:])

def mermaidize(body):
    return body, 'class="mermaid"' in body

def callouts(body):
    body = re.sub(r"<blockquote>\s*<p>(✅|📷|⚠️|💡)", lambda m: f'<blockquote class="callout c{ord(m.group(1)[0])}"><p>{m.group(1)}', body)
    return body

# ----------------------------------------------------------------------------- site resolver
def site_resolver(copied):
    def resolve(target, page_out):
        try:
            rel = PurePosixPath(target.relative_to(ROOT).as_posix())
        except ValueError:
            return None
        if target.is_dir():
            readme = target / "README.md"
            if readme.exists() and out_path_for_md(readme):
                return relhref(page_out, out_path_for_md(readme))
            if str(rel).startswith("shared-data/data"):
                return relhref(page_out, "downloads/index.html") + "#data"
            return f"{REPO_URL}/tree/{BRANCH}/{rel}"
        if target.suffix == ".md":
            op = out_path_for_md(target)
            return relhref(page_out, op) if op else f"{REPO_URL}/blob/{BRANCH}/{rel}"
        if str(rel) in copied:
            return relhref(page_out, rel)
        if str(rel).startswith("shared-data/data"):
            return relhref(page_out, "downloads/index.html") + "#data"
        return f"{REPO_URL}/blob/{BRANCH}/{rel}"
    return resolve

# ----------------------------------------------------------------------------- layout
CSS = (HERE / "site.css").read_text(encoding="utf-8")

def sidebar(course_slug, page_out):
    c = next(c for c in CAT if c["slug"] == course_slug)
    parts = [f'<p class="sb-course"><a href="{relhref(page_out, f"{c["slug"]}/index.html")}">{c["name"]}</a></p>']
    for lv in c["levels"]:
        lvl_href = relhref(page_out, f"{c['slug']}/level-{lv['num']}/index.html")
        open_attr = " open" if f"/level-{lv['num']}/" in f"/{page_out}" else ""
        items = []
        for m in lv["modules"]:
            mdir = f"{c['slug']}/level-{lv['num']}/{m['slug']}/"
            cur = ' class="current"' if str(page_out).startswith(mdir) else ""
            label = f"{m['num']:02d} · {html.escape(m['title'])}"
            items.append(f'<li{cur}><a href="{relhref(page_out, mdir + "index.html")}">{label}</a></li>')
        parts.append(f'<details class="sb-level"{open_attr}><summary>Level {lv["num"]}: {html.escape(lv["name"])}</summary>'
                     f'<p class="sb-overview"><a href="{lvl_href}">Level overview and syllabus</a></p><ol>{"".join(items)}</ol></details>')
    return "<nav class=\"sidebar\" aria-label=\"Course modules\">" + "".join(parts) + "</nav>"

def page(title, body, page_out, course=None, crumbs=(), mermaid=False, description=""):
    r = lambda p: relhref(page_out, p)
    nav = [("Start here", "index.html"), ("Power BI", "powerbi/index.html"), ("Tableau", "tableau/index.html"),
           ("Data", "data/index.html"), ("Downloads", "downloads/index.html"), ("For instructors", "instructors/index.html")]
    navhtml = "".join(f'<a href="{r(h)}">{t}</a>' for t, h in nav)
    crumbhtml = ""
    if crumbs:
        crumbhtml = '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(
            f'<a href="{r(h)}">{html.escape(t)}</a>' if h else html.escape(t) for t, h in crumbs) + "</nav>"
    side = sidebar(course, page_out) if course else ""
    layout = "with-sidebar" if course else "no-sidebar"
    mer = ('<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>'
           '<script>mermaid.initialize({startOnLoad:true, theme: matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "default"});</script>') if mermaid else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Meridian Analytics Academy</title>
<meta name="description" content="{html.escape(description or 'Free Power BI and Tableau course with slides, hands-on labs and quizzes.')}">
<link rel="stylesheet" href="{r('assets/site.css')}"></head>
<body class="{course or 'home'}">
<header class="top"><a class="brand" href="{r('index.html')}"><span class="brand-mark" aria-hidden="true">◆</span> Meridian Analytics Academy</a>
<button class="menu" aria-label="Menu" onclick="document.body.classList.toggle('nav-open')">☰</button>
<nav class="topnav">{navhtml}</nav></header>
<div class="layout {layout}">{side}<main>{crumbhtml}<article class="content">{body}</article></main></div>
<footer class="foot"><p>Meridian Outfitters is a fictional company and all data is synthetic. Course source: <a href="{REPO_URL}">{REPO_URL.replace('https://','')}</a></p></footer>
{mer}</body></html>"""

def write(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")

def human(n):
    for u in ["B", "KB", "MB", "GB"]:
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u in ("B", "KB") else f"{n:.1f} {u}"
        n /= 1024

# ----------------------------------------------------------------------------- module chrome
def module_steps(c, lv, m, page_out, bundle_href=None):
    r = lambda p: relhref(page_out, p)
    base = f"{c['slug']}/level-{lv['num']}/{m['slug']}/"
    steps = []
    if m["pptx"]:
        steps.append(("Watch", "Slides (PowerPoint)", r(base + m["pptx"].name), "Download the deck; the speaker notes are the lecture.", True))
    for p in m["pages"]:
        hint = {"lab": "Hands-on, step by step, with checkpoints.", "quiz": "Check yourself; answers are hidden until you reveal them.",
                "project-brief": "What to build for the capstone.", "rubric": "How the capstone is graded; self-check included.",
                "solution-walkthrough": "The reference solution. Try it yourself first.", "practice-exam": "Certification-style practice questions."}[p]
        verb = {"lab": "Do", "quiz": "Check"}.get(p, "Read")
        steps.append((verb, PAGE_LABEL[p], r(base + p + ".html"), hint, False))
    cards = "".join(
        f'<a class="step" href="{h}"{" download" if dl else ""}><span class="step-n">{i}</span><span class="step-verb">{v}</span>'
        f'<span class="step-title">{html.escape(t)}{" ⬇" if dl else ""}</span><span class="step-hint">{html.escape(hint)}</span></a>'
        for i, (v, t, h, hint, dl) in enumerate(steps, 1))
    extra = f'<p class="bundle-note">Prefer offline? <a href="{bundle_href}">Download all of Level {lv["num"]}</a> (slides, labs, quizzes and data in one zip).</p>' if bundle_href else ""
    return f'<div class="steps">{cards}</div>{extra}'

def prevnext(c, lv, m, page_out):
    flat = [(l, mm) for l in c["levels"] for mm in l["modules"]]
    i = next(k for k, (l, mm) in enumerate(flat) if mm is m)
    out = []
    if i > 0:
        l, mm = flat[i - 1]
        out.append(f'<a class="pn prev" href="{relhref(page_out, f"{c["slug"]}/level-{l["num"]}/{mm["slug"]}/index.html")}">← L{l["num"]} · {mm["num"]:02d} {html.escape(mm["title"])}</a>')
    else:
        out.append("<span></span>")
    if i < len(flat) - 1:
        l, mm = flat[i + 1]
        out.append(f'<a class="pn next" href="{relhref(page_out, f"{c["slug"]}/level-{l["num"]}/{mm["slug"]}/index.html")}">L{l["num"]} · {mm["num"]:02d} {html.escape(mm["title"])} →</a>')
    return '<nav class="prevnext">' + "".join(out) + "</nav>"

def bundle_name(c, lv):
    return f"Meridian-{c['name'].replace(' ', '')}-Level-{lv['num']}.zip"

# ----------------------------------------------------------------------------- build site
def build_site():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    (OUT / "assets" / "site.css").write_text(CSS, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")

    # copy module assets (slides, snippets) so links work
    copied = set()
    for c in CAT:
        for lv in c["levels"]:
            for m in lv["modules"]:
                for f in m["dir"].rglob("*"):
                    if f.is_file() and f.suffix not in (".md",) and f.name != "deck.json" and "__pycache__" not in f.parts:
                        rel = f.relative_to(ROOT).as_posix()
                        dst = OUT / rel
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(f, dst)
                        copied.add(rel)
    resolve = site_resolver(copied)
    pages = 0

    def render_file(src, kind, course=None, crumbs=(), top=""):
        nonlocal pages
        out = out_path_for_md(src)
        body = render_md(src.read_text(encoding="utf-8"))
        body = rewrite_links(body, src, out, resolve)
        body = collapse_sections(body, kind)
        body, mer = mermaidize(body)
        body = callouts(body)
        write(out, page(h1_of(src), top + body if not top else body.replace("</h1>", "</h1>" + top, 1) if "</h1>" in body else top + body,
                        out, course=course, crumbs=crumbs, mermaid=mer))
        pages += 1
        return out

    # home
    sh = HERE / "start-here.md"
    body = render_md(sh.read_text(encoding="utf-8"))
    write("index.html", page("Start here", body, "index.html", description="A free, self-paced Power BI and Tableau course built around one company."))
    pages += 1

    for c in CAT:
        # course page
        rows = []
        for lv in c["levels"]:
            b = bundle_name(c, lv)
            mods = "".join(f'<li><a href="level-{lv["num"]}/{m["slug"]}/index.html">{m["num"]:02d} · {html.escape(m["title"])}</a></li>' for m in lv["modules"])
            rows.append(f'<section class="level-card"><h2><a href="level-{lv["num"]}/index.html">Level {lv["num"]}: {html.escape(lv["name"])}</a></h2>'
                        f'<p>{len(lv["modules"])} modules · <a href="level-{lv["num"]}/index.html">syllabus and setup</a> · <a href="../downloads/{b}">download Level {lv["num"]} (zip)</a></p><ol class="modlist">{mods}</ol></section>')
        body = (f'<h1>{c["name"]}</h1><p class="lede">{c["blurb"]}</p>'
                f'<p>New here? Read <a href="../index.html">Start here</a>, then begin with Level 1, Module 01. Each module is slides, then a lab, then a quiz.</p>'
                + "".join(rows))
        write(f"{c['slug']}/index.html", page(c["name"], body, f"{c['slug']}/index.html", course=c["slug"],
                                              crumbs=[("Start here", "index.html"), (c["name"], None)]))
        pages += 1
        for lv in c["levels"]:
            lvcrumbs = [("Start here", "index.html"), (c["name"], f"{c['slug']}/index.html"), (f"Level {lv['num']}", None)]
            b = bundle_name(c, lv)
            top = (f'<div class="level-start"><a class="btn" href="{lv["modules"][0]["slug"]}/index.html">Start Module 01 →</a>'
                   f'<a class="btn ghost" href="../../downloads/{b}">Download Level {lv["num"]} (zip)</a></div>')
            render_file(lv["dir"] / "README.md", "level", course=c["slug"], crumbs=lvcrumbs, top=top)
            if (lv["dir"] / "CURRICULUM.md").exists():
                render_file(lv["dir"] / "CURRICULUM.md", "curriculum", course=c["slug"],
                            crumbs=lvcrumbs[:-1] + [(f"Level {lv['num']}", f"{c['slug']}/level-{lv['num']}/index.html"), ("Curriculum", None)])
            if lv["starter"]:
                render_file(lv["dir"] / "starter" / "README.md", "starter", course=c["slug"],
                            crumbs=lvcrumbs[:-1] + [(f"Level {lv['num']}", f"{c['slug']}/level-{lv['num']}/index.html"), ("Starter", None)])
            for m in lv["modules"]:
                mcrumbs = [("Start here", "index.html"), (c["name"], f"{c['slug']}/index.html"),
                           (f"Level {lv['num']}", f"{c['slug']}/level-{lv['num']}/index.html"), (f"Module {m['num']:02d}", None)]
                mout = PurePosixPath(f"{c['slug']}/level-{lv['num']}/{m['slug']}/index.html")
                steps = module_steps(c, lv, m, mout, bundle_href=relhref(mout, f"downloads/{b}"))
                src = m["dir"] / "README.md"
                body = render_md(src.read_text(encoding="utf-8"))
                body = rewrite_links(body, src, mout, resolve)
                body = body.replace("</h1>", "</h1>" + steps, 1)
                body, mer = mermaidize(body)
                write(mout, page(m["title"], callouts(body) + prevnext(c, lv, m, mout), mout, course=c["slug"], crumbs=mcrumbs, mermaid=mer))
                pages += 1
                for p in m["pages"]:
                    psrc = m["dir"] / f"{p}.md"
                    pout = out_path_for_md(psrc)
                    pc = mcrumbs[:-1] + [(f"Module {m['num']:02d}", str(mout)), (PAGE_LABEL[p], None)]
                    body = render_md(psrc.read_text(encoding="utf-8"))
                    body = rewrite_links(body, psrc, pout, resolve)
                    body = collapse_sections(body, p)
                    body, mer = mermaidize(body)
                    tabs = '<nav class="tabs">' + f'<a href="index.html">Overview</a>' + "".join(
                        f'<a href="{q}.html"{" class=\"on\"" if q == p else ""}>{PAGE_LABEL[q]}</a>' for q in m["pages"])
                    if m["pptx"]:
                        tabs += f'<a href="{m["pptx"].name}" download>Slides ⬇</a>'
                    tabs += "</nav>"
                    write(pout, page(f"{PAGE_LABEL[p]}: {m['title']}", tabs + callouts(body) + prevnext(c, lv, m, pout),
                                     pout, course=c["slug"], crumbs=pc, mermaid=mer))
                    pages += 1

    # data
    for src, crumb in [(ROOT / "shared-data/DATA_DICTIONARY.md", "Data dictionary"), (ROOT / "shared-data/REFERENCE_NUMBERS.md", "Reference numbers")]:
        out = out_path_for_md(src)
        body = render_md(src.read_text(encoding="utf-8"))
        body = rewrite_links(body, src, out, resolve)
        if crumb == "Data dictionary":
            body = body.replace("</h1>", '</h1><p class="lede">All labs use this data. Download it from <a href="../downloads/index.html#data">Downloads</a>; the course bundles already include it. <a href="reference-numbers.html">Reference numbers</a> lists every answer-key value.</p>', 1)
        write(out, page(crumb, callouts(body), out, crumbs=[("Start here", "index.html"), ("Data", "data/index.html") if crumb != "Data dictionary" else ("Data", None)] + ([(crumb, None)] if crumb != "Data dictionary" else [])))
        pages += 1

    # instructors
    docs = []
    for src in sorted((ROOT / "docs").glob("*.md")):
        out = out_path_for_md(src)
        body = rewrite_links(render_md(src.read_text(encoding="utf-8")), src, out, resolve)
        write(out, page(h1_of(src), body, out, crumbs=[("Start here", "index.html"), ("For instructors", "instructors/index.html"), (h1_of(src), None)]))
        docs.append((h1_of(src), out.name)); pages += 1
    curr = "".join(f'<li><a href="../{c["slug"]}/level-{lv["num"]}/curriculum.html">{c["name"]} Level {lv["num"]} curriculum</a></li>'
                   for c in CAT for lv in c["levels"] if (lv["dir"] / "CURRICULUM.md").exists())
    body = f"""<h1>For instructors</h1>
<p class="lede">Everything here also works in a classroom. Each module has a slide deck with full speaker notes, a lab with an answer key, and a quiz with answers. Each level has a syllabus, 6- and 12-week schedules, grading weights and certification mapping in its overview page.</p>
<h2>Teaching a module</h2><ol><li>Present the slides (about 60 minutes); the speaker notes are a full script.</li><li>Run the lab in class or as homework (60–90 minutes). Checkpoints give exact numbers so students self-verify.</li><li>Use the quiz as an exit ticket. Answers are on the same page, hidden until revealed.</li><li>Grade capstones with the rubric; each capstone has a reference solution.</li></ol>
<h2>Level syllabi</h2><ul>{"".join(f'<li><a href="../{c["slug"]}/level-{lv["num"]}/index.html">{c["name"]} Level {lv["num"]}: {html.escape(lv["name"])}</a></li>' for c in CAT for lv in c["levels"])}</ul>
<h2>Curriculum design documents</h2><ul>{curr}</ul>
<h2>Authoring and tooling</h2><ul>{"".join(f'<li><a href="{f}">{html.escape(t)}</a></li>' for t, f in docs)}<li><a href="{REPO_URL}">Source repository</a>: edit a lab's <code>.md</code> file or a deck's <code>deck.json</code>; the site and downloads rebuild automatically on every push.</li></ul>
<h2>Known limits</h2><ul><li>Labs contain no screenshots yet; each marks where one belongs (📷). One pass through the labs in the real apps fills them in.</li><li>Product menus change monthly; where an author was unsure of a label, the lab describes the location instead.</li><li>There are no finished .pbix/.twbx solution files; answer keys give every formula and value.</li></ul>"""
    write("instructors/index.html", page("For instructors", body, "instructors/index.html", crumbs=[("Start here", "index.html"), ("For instructors", None)]))
    pages += 1
    return pages

# ----------------------------------------------------------------------------- bundles
HANDOUT_CSS = CSS

def bundle_resolver(c, lv, mod_slug):
    """Links inside an offline bundle: same-level module files resolve locally, everything else goes online."""
    level_dir = (ROOT / c["slug"] / f"level-{lv['num']}").resolve()
    def resolve(target, page_out):
        try:
            rel = PurePosixPath(target.relative_to(ROOT).as_posix())
        except ValueError:
            return None
        if str(rel).startswith("shared-data/data"):
            sub = PurePosixPath(*rel.parts[2:]) if len(rel.parts) > 2 else PurePosixPath(".")
            return relhref(page_out, PurePosixPath("data") / sub)
        try:
            inner = target.relative_to(level_dir)
        except ValueError:
            op = out_path_for_md(target) if target.suffix == ".md" else None
            if op:
                return SITE_URL + str(op)
            return f"{REPO_URL}/blob/{BRANCH}/{rel}"
        inner = PurePosixPath(inner.as_posix())
        if target.is_dir():
            return relhref(page_out, inner / "overview.html") if (target / "README.md").exists() else relhref(page_out, "START-HERE.html")
        if target.suffix == ".md":
            name = "overview.html" if target.name == "README.md" else target.stem + ".html"
            if inner.parent == PurePosixPath("."):
                return relhref(page_out, "START-HERE.html")
            return relhref(page_out, inner.parent / name)
        return relhref(page_out, inner)
    return resolve

def handout(title, body):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><style>{HANDOUT_CSS}</style></head><body class="handout"><main><article class="content">{body}</article></main>
<footer class="foot"><p>Offline copy. Online version: <a href="{SITE_URL}">{SITE_URL}</a></p></footer></body></html>"""

def build_bundles():
    dl = OUT / "downloads"
    dl.mkdir(parents=True, exist_ok=True)
    made = []
    data_root = ROOT / "shared-data" / "data"
    for c in CAT:
        for lv in c["levels"]:
            name = bundle_name(c, lv)
            folder = name[:-4]
            zpath = dl / name
            with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
                def addtext(path, text):
                    z.writestr(f"{folder}/{path}", text)
                rows = []
                for m in lv["modules"]:
                    res = bundle_resolver(c, lv, m["slug"])
                    for md in ["README"] + m["pages"]:
                        src = m["dir"] / f"{md}.md"
                        outname = "overview.html" if md == "README" else f"{md}.html"
                        pout = PurePosixPath(m["slug"]) / outname
                        body = render_md(src.read_text(encoding="utf-8"))
                        body = rewrite_links(body, src, pout, res)
                        body = collapse_sections(body, md)
                        body, _ = mermaidize(body)
                        nav = (f'<nav class="tabs"><a href="../START-HERE.html">All modules</a><a href="overview.html">Overview</a>'
                               + "".join(f'<a href="{q}.html">{PAGE_LABEL[q]}</a>' for q in m["pages"])
                               + (f'<a href="{m["pptx"].name}">Slides</a>' if m["pptx"] else "") + "</nav>")
                        addtext(str(pout), handout(f"{PAGE_LABEL.get(md, 'Overview')}: {m['title']}", nav + callouts(body)))
                    for f in m["dir"].rglob("*"):
                        if f.is_file() and f.suffix != ".md" and f.name != "deck.json" and "__pycache__" not in f.parts:
                            z.write(f, f"{folder}/{m['slug']}/{f.relative_to(m['dir']).as_posix()}")
                    links = " · ".join([f'<a href="{m["slug"]}/overview.html">Overview</a>']
                                       + ([f'<a href="{m["slug"]}/{m["pptx"].name}">Slides</a>'] if m["pptx"] else [])
                                       + [f'<a href="{m["slug"]}/{q}.html">{PAGE_LABEL[q]}</a>' for q in m["pages"]])
                    rows.append(f"<tr><td>{m['num']:02d}</td><td><strong>{html.escape(m['title'])}</strong></td><td>{links}</td></tr>")
                # level overview + start page
                lsrc = lv["dir"] / "README.md"
                lbody = rewrite_links(render_md(lsrc.read_text(encoding="utf-8")), lsrc, PurePosixPath("level-overview.html"),
                                      bundle_resolver(c, lv, ""))
                if lv["starter"]:
                    ssrc = lv["dir"] / "starter" / "README.md"
                    sb = rewrite_links(render_md(ssrc.read_text(encoding="utf-8")), ssrc, PurePosixPath("starter/overview.html"), bundle_resolver(c, lv, ""))
                    addtext("starter/overview.html", handout(f"{c['name']} Level {lv['num']} starter", '<nav class="tabs"><a href="../START-HERE.html">All modules</a></nav>' + sb))
                    for f in (lv["dir"] / "starter").rglob("*"):
                        if f.is_file() and f.suffix != ".md":
                            z.write(f, f"{folder}/starter/{f.relative_to(lv['dir'] / 'starter').as_posix()}")
                addtext("level-overview.html", handout(f"{c['name']} Level {lv['num']} overview", '<nav class="tabs"><a href="START-HERE.html">All modules</a></nav>' + lbody))
                datasets = ", ".join(DATA_FOR_LEVEL[lv["num"]])
                start = f"""<h1>{c['name']} · Level {lv['num']}: {html.escape(lv['name'])}</h1>
<p class="lede">Open the modules in order. For each one: <strong>1</strong> open the slides and read the speaker notes, <strong>2</strong> do the lab, <strong>3</strong> take the quiz.</p>
<p>The data for the labs is in the <code>data</code> folder next to this page ({datasets}). When a lab says <code>shared-data/data/L1-core/</code>, use this bundle's <code>data/L1-core/</code> folder. Copy it to a short path such as <code>C:\\Meridian\\data</code> (Windows) or <code>~/Meridian/data</code> (Mac) before you start.</p>
<p><a href="level-overview.html">Level overview, setup and syllabus</a> · <a href="data/DATA_DICTIONARY.html">Data dictionary</a> · <a href="data/REFERENCE_NUMBERS.html">Reference numbers</a> · Online version: <a href="{SITE_URL}{c['slug']}/level-{lv['num']}/index.html">{SITE_URL}</a></p>
<table><thead><tr><th>#</th><th>Module</th><th>Open</th></tr></thead><tbody>{''.join(rows)}</tbody></table>"""
                addtext("START-HERE.html", handout(f"{c['name']} Level {lv['num']}: start here", start))
                for doc in ["DATA_DICTIONARY", "REFERENCE_NUMBERS"]:
                    s = ROOT / "shared-data" / f"{doc}.md"
                    addtext(f"data/{doc}.html", handout(doc.replace("_", " ").title(),
                            '<nav class="tabs"><a href="../START-HERE.html">All modules</a></nav>' + rewrite_links(render_md(s.read_text(encoding="utf-8")), s, PurePosixPath(f"data/{doc}.html"), bundle_resolver(c, lv, ""))))
                for ds in DATA_FOR_LEVEL[lv["num"]]:
                    for f in sorted((data_root / ds).rglob("*")):
                        if f.is_file():
                            z.write(f, f"{folder}/data/{f.relative_to(data_root).as_posix()}")
                addtext("README.txt", f"{c['name']} Level {lv['num']} - Meridian Analytics Academy\n\nOpen START-HERE.html in your web browser.\nOnline version: {SITE_URL}\n")
            made.append((name, zpath.stat().st_size, f"{c['name']} Level {lv['num']}: {lv['name']}", f"{len(lv['modules'])} modules: slides, labs, quizzes, code snippets and data ({datasets})"))
    # data-only bundles
    for label, sets, fname in [("Level 1 data", DATA_FOR_LEVEL[1], "Meridian-Data-Level-1.zip"),
                               ("Level 1–2 data", DATA_FOR_LEVEL[2], "Meridian-Data-Level-2.zip"),
                               ("All data (Levels 1–3, incl. SQLite database)", DATA_FOR_LEVEL[3], "Meridian-Data-All.zip")]:
        zpath = dl / fname
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for ds in sets:
                for f in sorted((data_root / ds).rglob("*")):
                    if f.is_file():
                        z.write(f, f"Meridian-data/{f.relative_to(data_root).as_posix()}")
            for doc in ["DATA_DICTIONARY.md", "REFERENCE_NUMBERS.md"]:
                z.write(ROOT / "shared-data" / doc, f"Meridian-data/{doc}")
        made.append((fname, zpath.stat().st_size, label, ", ".join(sets)))
    return made

def write_downloads_page(made):
    course_rows = "".join(f'<tr><td><a class="dl" href="{n}" download>{html.escape(t)}</a></td><td>{html.escape(d)}</td><td style="white-space:nowrap">{human(s)}</td></tr>'
                          for n, s, t, d in made if n.startswith("Meridian-") and "Data" not in n)
    data_rows = "".join(f'<tr><td><a class="dl" href="{n}" download>{html.escape(t)}</a></td><td>{html.escape(d)}</td><td style="white-space:nowrap">{human(s)}</td></tr>'
                        for n, s, t, d in made if "Data" in n)
    body = f"""<h1>Downloads</h1>
<p class="lede">Each bundle is one zip file with everything for a level: slides, lab and quiz pages you can read offline, code snippets, and the data. Unzip it and open <strong>START-HERE.html</strong> in your browser.</p>
<h2 id="courses">Course bundles</h2>
<table><thead><tr><th>Bundle</th><th>Contents</th><th>Size</th></tr></thead><tbody>{course_rows}</tbody></table>
<h2 id="data">Data only</h2>
<p>Already have the slides? Get just the data. Level 1 needs only the Level 1 data; later levels add tables.</p>
<table><thead><tr><th>Bundle</th><th>Contents</th><th>Size</th></tr></thead><tbody>{data_rows}</tbody></table>
<h2>Opening the files</h2>
<ul><li><strong>Slides (.pptx)</strong> open in PowerPoint, Keynote, Google Slides (upload to Google Drive) or LibreOffice Impress. Turn on speaker notes to read the lecture.</li>
<li><strong>Data (.csv, .xlsx)</strong> opens in Power BI, Tableau or Excel. <code>meridian.db</code> is a SQLite database used in Levels 2–3.</li>
<li><strong>Snippets (.dax, .m, .txt, .json)</strong> are plain text; open them in Notepad or TextEdit and copy the formulas.</li></ul>"""
    write("downloads/index.html", page("Downloads", body, "downloads/index.html", crumbs=[("Start here", "index.html"), ("Downloads", None)]))

if __name__ == "__main__":
    n = build_site()
    made = build_bundles()
    write_downloads_page(made)
    total = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"site: {n + 1} pages, {len(made)} downloads, {human(total)} total -> {OUT}")
    for name, size, *_ in made:
        print(f"  {name:40s} {human(size)}")
