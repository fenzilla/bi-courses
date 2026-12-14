#!/usr/bin/env node
/**
 * build_deck.js — render a module deck spec (JSON) to .pptx
 *
 *   node build_deck.js path/to/deck.json [out.pptx]
 *
 * The spec format is documented in docs/DECK_SPEC.md. Every slide type listed
 * there is implemented below. Themes are selected by spec.course
 * ("powerbi" | "tableau" | "claude").
 */
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require("./apply_theme.js");

let React, ReactDOMServer, sharp, iconPacks;
try {
  React = require("react");
  ReactDOMServer = require("react-dom/server");
  sharp = require("sharp");
  iconPacks = { fa: require("react-icons/fa"), md: require("react-icons/md"), bi: require("react-icons/bi"), tb: require("react-icons/tb") };
} catch (e) {
  console.warn("icons unavailable:", e.message.split("\n")[0]);
}

// ----------------------------------------------------------------------------- themes
const THEMES = {
  powerbi: {
    name: "Meridian Power BI", headFontFace: "Cambria", bodyFontFace: "Calibri",
    colors: { dk1: "1F1F1F", lt1: "FFFFFF", dk2: "3A2E12", lt2: "FBF5E6", accent1: "F2C811", accent2: "E8893E", accent3: "2A6F97", accent4: "4C9A2A", accent5: "8E3B46", accent6: "6B6B6B", hlink: "2A6F97", folHlink: "8E3B46" },
    label: "Power BI",
  },
  tableau: {
    name: "Meridian Tableau", headFontFace: "Cambria", bodyFontFace: "Calibri",
    colors: { dk1: "1B2A41", lt1: "FFFFFF", dk2: "0F3B57", lt2: "EEF4F8", accent1: "E8762C", accent2: "1F77B4", accent3: "5EA6A6", accent4: "7E57C2", accent5: "C44E52", accent6: "6B6B6B", hlink: "1F77B4", folHlink: "7E57C2" },
    label: "Tableau",
  },
  claude: {
    name: "Meridian Claude Architect", headFontFace: "Cambria", bodyFontFace: "Calibri",
    colors: { dk1: "1F1D1A", lt1: "FFFFFF", dk2: "3D2E25", lt2: "F5EFE6", accent1: "D97757", accent2: "6A8CAF", accent3: "7A9A5A", accent4: "B58B3F", accent5: "8E4A5A", accent6: "6B6B6B", hlink: "6A8CAF", folHlink: "8E4A5A" },
    label: "Claude Architect",
  },
};

// ----------------------------------------------------------------------------- helpers
const W = 13.333, H = 7.5; // LAYOUT_WIDE
const M = 0.6;             // margin
const CONTENT_Y = 1.45;    // top of content area under title
const CONTENT_H = H - CONTENT_Y - 0.75;

const iconCache = new Map();
async function iconPng(name, hexColor, px = 256) {
  if (!iconPacks || !name) return null;
  const key = `${name}|${hexColor}|${px}`;
  if (iconCache.has(key)) return iconCache.get(key);
  const pack = iconPacks[name.slice(0, 2).toLowerCase()];
  const Comp = pack && pack[name];
  if (!Comp) { console.warn("unknown icon", name); return null; }
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + hexColor, size: px }));
  const buf = await sharp(Buffer.from(svg)).resize(px, px).png().toBuffer();
  const data = "image/png;base64," + buf.toString("base64");
  iconCache.set(key, data);
  return data;
}

// crude text-fit: returns a font size (pt) so `lines` of text fit in w x h inches
function fitFont(lines, w, h, maxPt, minPt = 12, lineSpacing = 1.25, charW = 0.47) {
  const texts = Array.isArray(lines) ? lines : [lines];
  for (let pt = maxPt; pt >= minPt; pt -= 1) {
    const cpl = Math.max(8, Math.floor((w * 72) / (pt * charW)));
    let n = 0;
    for (const t of texts) n += Math.max(1, Math.ceil(String(t).length / cpl));
    const need = (n * pt * lineSpacing) / 72 + (texts.length - 1) * (pt * 0.35) / 72;
    if (need <= h) return pt;
  }
  return minPt;
}

function esc(s) { return String(s == null ? "" : s); }

// ----------------------------------------------------------------------------- main
async function build(specPath, outPath) {
  const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
  const theme = THEMES[spec.course] || THEMES.powerbi;
  const T = theme.colors;
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.theme = { headFontFace: theme.headFontFace, bodyFontFace: theme.bodyFontFace };
  pres.author = spec.author || "Meridian Outfitters Analytics Academy";
  pres.title = `${spec.courseTitle || theme.label} L${spec.level} M${String(spec.module).padStart(2, "0")}: ${spec.title}`;
  const C = pres.SchemeColor;
  const footerText = `${spec.courseTitle || theme.label} · Level ${spec.level} · Module ${spec.module}: ${spec.title}`;

  // ---- layouts
  pres.defineSlideMaster({
    title: "DARK", background: { color: T.dk1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 2.3, w: W - 2 * M, h: 1.6, fontSize: 44, bold: true, color: T.lt1, valign: "bottom", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: M, y: 4.05, w: W - 2 * M, h: 1.2, fontSize: 20, color: T.lt2, valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT", background: { color: T.lt1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.45, w: W - 2 * M, h: 0.9, fontSize: 32, bold: true, color: T.dk1, valign: "middle", margin: 0 }, text: "" } },
      { text: { text: footerText, options: { x: M, y: H - 0.45, w: W - 2.2, h: 0.3, fontSize: 10, color: T.accent6, margin: 0 } } },
    ],
    slideNumber: { x: W - M - 0.8, y: H - 0.45, w: 0.8, h: 0.3, fontSize: 10, color: T.accent6, align: "right" },
  });
  pres.defineSlideMaster({
    title: "TINT", background: { color: T.lt2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.45, w: W - 2 * M, h: 0.9, fontSize: 32, bold: true, color: T.dk1, valign: "middle", margin: 0 }, text: "" } },
      { text: { text: footerText, options: { x: M, y: H - 0.45, w: W - 2.2, h: 0.3, fontSize: 10, color: T.accent6, margin: 0 } } },
    ],
    slideNumber: { x: W - M - 0.8, y: H - 0.45, w: 0.8, h: 0.3, fontSize: 10, color: T.accent6, align: "right" },
  });

  let section = "Introduction";
  pres.addSection({ title: section });
  const warnings = [];

  const addNotes = (slide, s, i) => {
    if (s.notes) slide.addNotes(esc(s.notes));
    else warnings.push(`slide ${i + 1} (${s.type}) has no speaker notes`);
  };

  // common: bullet text runs
  const bulletRuns = (items, opts = {}) => items.map((b, i) => {
    const sub = typeof b === "object";
    const text = sub ? b.text : b;
    return { text: esc(text), options: { bullet: sub && b.level ? { indent: 18 } : true, indentLevel: sub && b.level ? b.level : 0, breakLine: i < items.length - 1, paraSpaceAfter: opts.space ?? 8, color: opts.color || C.text1, fontSize: opts.fontSize } };
  });

  const circleIcon = async (slide, x, y, d, iconName, fillHex, iconHex, fallbackText) => {
    slide.addShape(pres.ShapeType.ellipse, { x, y, w: d, h: d, fill: { color: fillHex }, line: { color: fillHex } });
    const png = await iconPng(iconName, iconHex, 256);
    if (png) slide.addImage({ data: png, x: x + d * 0.22, y: y + d * 0.22, w: d * 0.56, h: d * 0.56 });
    else if (fallbackText != null) slide.addText(String(fallbackText), { x, y, w: d, h: d, align: "center", valign: "middle", fontSize: Math.round(d * 20), bold: true, color: iconHex, isTextBox: true, margin: 0 });
  };

  const card = (slide, x, y, w, h, fillHex) => slide.addShape(pres.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.12, fill: { color: fillHex }, line: { color: fillHex }, shadow: { type: "outer", blur: 6, offset: 2, angle: 90, color: "000000", opacity: 0.12 } });

  for (let i = 0; i < spec.slides.length; i++) {
    const s = spec.slides[i];
    let slide;
    switch (s.type) {
      // ------------------------------------------------------------------ title
      case "title": {
        slide = pres.addSlide({ masterName: "DARK", sectionTitle: section });
        slide.addShape(pres.ShapeType.roundRect, { x: M, y: 1.2, w: 3.2, h: 0.55, rectRadius: 0.27, fill: { color: T.accent1 }, line: { color: T.accent1 } });
        slide.addText(`Level ${spec.level}  ·  Module ${spec.module}`, { x: M, y: 1.2, w: 3.2, h: 0.55, align: "center", valign: "middle", fontSize: 14, bold: true, color: T.dk1, isTextBox: true, margin: 0 });
        slide.addText(esc(spec.title), { placeholder: "title" });
        slide.addText(esc(s.subtitle || spec.subtitle || ""), { placeholder: "body" });
        slide.addText(`${spec.courseTitle || theme.label}  ·  Meridian Outfitters Analytics Academy`, { x: M, y: H - 1.0, w: W - 2 * M, h: 0.4, fontSize: 12, color: T.accent6, isTextBox: true, margin: 0 });
        const png = await iconPng(s.icon || spec.icon || "FaChartBar", T.accent1, 512);
        if (png) slide.addImage({ data: png, x: W - M - 1.6, y: 0.9, w: 1.4, h: 1.4 });
        break;
      }
      // ------------------------------------------------------------------ agenda
      case "agenda": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title || "Agenda"), { placeholder: "title" });
        const items = s.items || [];
        const cols = items.length > 6 ? 2 : 1;
        const perCol = Math.ceil(items.length / cols);
        const rowH = Math.min(0.85, CONTENT_H / perCol);
        for (let k = 0; k < items.length; k++) {
          const col = Math.floor(k / perCol), row = k % perCol;
          const x = M + col * ((W - 2 * M) / cols), y = CONTENT_Y + row * rowH;
          slide.addShape(pres.ShapeType.ellipse, { x, y: y + 0.08, w: 0.55, h: 0.55, fill: { color: T.accent1 }, line: { color: T.accent1 } });
          slide.addText(String(k + 1), { x, y: y + 0.08, w: 0.55, h: 0.55, align: "center", valign: "middle", fontSize: 16, bold: true, color: T.dk1, isTextBox: true, margin: 0 });
          slide.addText(esc(items[k]), { x: x + 0.75, y, w: (W - 2 * M) / cols - 1.0, h: rowH - 0.05, fontSize: fitFont(items[k], (W - 2 * M) / cols - 1.0, rowH - 0.1, 22, 14), color: C.text1, valign: "middle", isTextBox: true, margin: 0 });
        }
        break;
      }
      // ------------------------------------------------------------------ section divider
      case "section": {
        section = esc(s.title);
        pres.addSection({ title: section });
        slide = pres.addSlide({ masterName: "DARK", sectionTitle: section });
        if (s.number != null) slide.addText(String(s.number).padStart(2, "0"), { x: M, y: 0.9, w: 3, h: 1.4, fontSize: 72, bold: true, color: T.accent1, isTextBox: true, margin: 0 });
        slide.addText(esc(s.title), { placeholder: "title" });
        if (s.kicker) slide.addText(esc(s.kicker), { placeholder: "body" });
        break;
      }
      // ------------------------------------------------------------------ bullets (+ optional callout / icon)
      case "bullets": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const hasSide = !!(s.callout || s.icon || s.image);
        const bw = hasSide ? (W - 2 * M) * 0.58 : W - 2 * M;
        const items = s.bullets || [];
        const fs = fitFont(items.map(b => (typeof b === "object" ? b.text : b)), bw - 0.4, CONTENT_H, 24, 14, 1.35);
        slide.addText(bulletRuns(items, { fontSize: fs, space: 10 }), { x: M, y: CONTENT_Y, w: bw, h: CONTENT_H, valign: "top", isTextBox: true, margin: 0.05 });
        if (hasSide) {
          const sx = M + bw + 0.4, sw = W - M - sx;
          if (s.callout) {
            card(slide, sx, CONTENT_Y, sw, Math.min(CONTENT_H, 3.6), T.lt2);
            await circleIcon(slide, sx + 0.3, CONTENT_Y + 0.3, 0.7, s.callout.icon || "FaLightbulb", T.accent1, T.dk1, "!");
            slide.addText(esc(s.callout.heading || "Key idea"), { x: sx + 1.15, y: CONTENT_Y + 0.3, w: sw - 1.4, h: 0.7, fontSize: 16, bold: true, color: T.dk1, valign: "middle", isTextBox: true, margin: 0 });
            slide.addText(esc(s.callout.text), { x: sx + 0.3, y: CONTENT_Y + 1.15, w: sw - 0.6, h: Math.min(CONTENT_H, 3.6) - 1.4, fontSize: fitFont(s.callout.text, sw - 0.6, Math.min(CONTENT_H, 3.6) - 1.5, 16, 12), color: C.text1, valign: "top", isTextBox: true, margin: 0 });
          } else if (s.image) {
            slide.addShape(pres.ShapeType.rect, { x: sx, y: CONTENT_Y, w: sw, h: CONTENT_H * 0.8, fill: { color: T.lt2 }, line: { color: T.accent6, dashType: "dash", width: 1 } });
            slide.addText([{ text: "Screenshot placeholder", options: { bold: true, breakLine: true } }, { text: esc(s.image), options: { fontSize: 12 } }], { x: sx + 0.2, y: CONTENT_Y + 0.2, w: sw - 0.4, h: CONTENT_H * 0.8 - 0.4, fontSize: 13, color: T.accent6, align: "center", valign: "middle", isTextBox: true, margin: 0 });
          } else if (s.icon) {
            await circleIcon(slide, sx + sw / 2 - 1.1, CONTENT_Y + 0.6, 2.2, s.icon, T.lt2, T.accent1);
          }
        }
        break;
      }
      // ------------------------------------------------------------------ two columns
      case "two_column": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const gap = 0.4, cw = (W - 2 * M - gap) / 2;
        for (const [k, col] of [[0, s.left], [1, s.right]]) {
          const x = M + k * (cw + gap);
          card(slide, x, CONTENT_Y, cw, CONTENT_H, k === 0 ? T.lt2 : T.lt1);
          if (k === 1) slide.addShape(pres.ShapeType.roundRect, { x, y: CONTENT_Y, w: cw, h: CONTENT_H, rectRadius: 0.12, fill: { color: T.lt1 }, line: { color: T.lt2, width: 1.5 } });
          slide.addText(esc(col.heading), { x: x + 0.3, y: CONTENT_Y + 0.2, w: cw - 0.6, h: 0.6, fontSize: 20, bold: true, color: k === 0 ? T.dk2 : T.accent3, valign: "middle", isTextBox: true, margin: 0 });
          const items = col.bullets || [];
          const fs = fitFont(items.map(b => (typeof b === "object" ? b.text : b)), cw - 0.7, CONTENT_H - 1.1, 20, 13, 1.35);
          slide.addText(bulletRuns(items, { fontSize: fs, space: 8 }), { x: x + 0.3, y: CONTENT_Y + 0.9, w: cw - 0.6, h: CONTENT_H - 1.1, valign: "top", isTextBox: true, margin: 0 });
        }
        break;
      }
      // ------------------------------------------------------------------ cards grid
      case "cards": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const cards = s.cards || [];
        const n = cards.length;
        const cols = n <= 3 ? n : n === 4 ? 2 : 3;
        const rows = Math.ceil(n / cols);
        const gap = 0.3;
        const cw = (W - 2 * M - gap * (cols - 1)) / cols, ch = (CONTENT_H - gap * (rows - 1)) / rows;
        const accents = [T.accent1, T.accent2, T.accent3, T.accent4, T.accent5, T.accent2];
        for (let k = 0; k < n; k++) {
          const c = cards[k];
          const x = M + (k % cols) * (cw + gap), y = CONTENT_Y + Math.floor(k / cols) * (ch + gap);
          card(slide, x, y, cw, ch, T.lt2);
          const d = Math.min(0.7, ch * 0.3);
          await circleIcon(slide, x + 0.25, y + 0.25, d, c.icon, accents[k % accents.length], T.lt1, k + 1);
          slide.addText(esc(c.heading), { x: x + 0.25 + d + 0.2, y: y + 0.25, w: cw - d - 0.7, h: d, fontSize: fitFont(c.heading, cw - d - 0.7, d, 19, 14), bold: true, color: T.dk1, valign: "middle", isTextBox: true, margin: 0 });
          const body = Array.isArray(c.text) ? c.text : [c.text];
          const bh = ch - d - 0.65;
          const fs = fitFont(body, cw - 0.5, bh, 17, 12, 1.3);
          if (Array.isArray(c.text)) slide.addText(bulletRuns(body, { fontSize: fs, space: 4 }), { x: x + 0.25, y: y + d + 0.4, w: cw - 0.5, h: bh, valign: "top", isTextBox: true, margin: 0 });
          else slide.addText(esc(c.text), { x: x + 0.25, y: y + d + 0.4, w: cw - 0.5, h: bh, fontSize: fs, color: C.text1, valign: "top", isTextBox: true, margin: 0 });
        }
        break;
      }
      // ------------------------------------------------------------------ process steps
      case "steps": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const steps = s.steps || [];
        const n = steps.length;
        const horizontal = n <= 5;
        if (horizontal) {
          const gap = 0.35, sw = (W - 2 * M - gap * (n - 1)) / n;
          for (let k = 0; k < n; k++) {
            const st = steps[k];
            const x = M + k * (sw + gap);
            slide.addShape(pres.ShapeType.chevron, { x, y: CONTENT_Y, w: sw, h: 0.8, fill: { color: k === 0 ? T.accent1 : T.dk2 }, line: { color: T.lt1 } });
            slide.addText(String(k + 1), { x, y: CONTENT_Y, w: sw, h: 0.8, align: "center", valign: "middle", fontSize: 20, bold: true, color: k === 0 ? T.dk1 : T.lt1, isTextBox: true, margin: 0 });
            slide.addText(esc(st.heading), { x, y: CONTENT_Y + 1.0, w: sw, h: 0.7, fontSize: fitFont(st.heading, sw, 0.7, 17, 13), bold: true, color: T.dk1, valign: "top", isTextBox: true, margin: 0 });
            if (st.text) slide.addText(esc(st.text), { x, y: CONTENT_Y + 1.75, w: sw, h: CONTENT_H - 1.9, fontSize: fitFont(st.text, sw, CONTENT_H - 2.0, 16, 12), color: C.text1, valign: "top", isTextBox: true, margin: 0 });
          }
        } else {
          const rowH = CONTENT_H / n;
          for (let k = 0; k < n; k++) {
            const st = steps[k];
            const y = CONTENT_Y + k * rowH;
            slide.addShape(pres.ShapeType.ellipse, { x: M, y: y + 0.05, w: 0.55, h: 0.55, fill: { color: T.accent1 }, line: { color: T.accent1 } });
            slide.addText(String(k + 1), { x: M, y: y + 0.05, w: 0.55, h: 0.55, align: "center", valign: "middle", fontSize: 15, bold: true, color: T.dk1, isTextBox: true, margin: 0 });
            slide.addText([{ text: esc(st.heading) + (st.text ? "  " : ""), options: { bold: true, color: T.dk1 } }, { text: esc(st.text || ""), options: { color: T.dk1 } }], { x: M + 0.75, y, w: W - 2 * M - 0.8, h: rowH - 0.05, fontSize: fitFont((st.heading || "") + " " + (st.text || ""), W - 2 * M - 0.8, rowH - 0.1, 16, 12), valign: "middle", isTextBox: true, margin: 0 });
          }
        }
        break;
      }
      // ------------------------------------------------------------------ comparison rows
      case "compare": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const rows = s.rows || [];
        const hasLabel = rows.some(r => r.length === 3);
        const lw = hasLabel ? 2.4 : 0;
        const cw = (W - 2 * M - lw - 0.2) / 2;
        const hh = 0.6, rh = Math.min(0.9, (CONTENT_H - hh - 0.1) / Math.max(rows.length, 1));
        const headers = [[s.left_heading, T.accent1, T.dk1], [s.right_heading, T.accent3, T.lt1]];
        headers.forEach(([txt, fill, col], k) => {
          const x = M + lw + k * (cw + 0.2);
          slide.addShape(pres.ShapeType.roundRect, { x, y: CONTENT_Y, w: cw, h: hh, rectRadius: 0.1, fill: { color: fill }, line: { color: fill } });
          slide.addText(esc(txt), { x, y: CONTENT_Y, w: cw, h: hh, align: "center", valign: "middle", fontSize: 18, bold: true, color: col, isTextBox: true, margin: 0 });
        });
        rows.forEach((r, ri) => {
          const y = CONTENT_Y + hh + 0.1 + ri * rh;
          const vals = r.length === 3 ? r.slice(1) : r;
          if (r.length === 3) slide.addText(esc(r[0]), { x: M, y, w: lw - 0.2, h: rh, fontSize: fitFont(r[0], lw - 0.3, rh, 14, 11), bold: true, color: T.dk2, valign: "middle", isTextBox: true, margin: 0 });
          vals.forEach((v, k) => {
            const x = M + lw + k * (cw + 0.2);
            if (ri % 2 === 0) slide.addShape(pres.ShapeType.rect, { x, y, w: cw, h: rh, fill: { color: T.lt2 }, line: { color: T.lt2 } });
            slide.addText(esc(v), { x: x + 0.15, y, w: cw - 0.3, h: rh, fontSize: fitFont(v, cw - 0.4, rh - 0.1, 17, 12), color: C.text1, valign: "middle", isTextBox: true, margin: 0 });
          });
        });
        break;
      }
      // ------------------------------------------------------------------ native table
      case "table": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const headers = s.headers || [];
        const body = (s.rows || []).slice(0, 12);
        const fs = body.length > 8 ? 12 : body.length > 5 ? 14 : 16;
        const data = [headers.map(h => ({ text: esc(h), options: { bold: true, color: T.lt1, fill: { color: T.dk2 }, fontSize: fs } }))]
          .concat(body.map((r, ri) => r.map(c => ({ text: esc(c), options: { fontSize: fs, color: T.dk1, fill: { color: ri % 2 ? T.lt1 : T.lt2 } } }))));
        slide.addTable(data, { x: M, y: CONTENT_Y, w: W - 2 * M, colW: s.colW, border: { type: "solid", color: T.lt2, pt: 0.75 }, fontFace: theme.bodyFontFace, valign: "middle", margin: 0.06, autoPage: false });
        if (s.caption) slide.addText(esc(s.caption), { x: M, y: H - 0.95, w: W - 2 * M, h: 0.4, fontSize: 12, italic: true, color: T.accent6, isTextBox: true, margin: 0 });
        break;
      }
      // ------------------------------------------------------------------ code
      case "code": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const hasSide = !!(s.explain && s.explain.length);
        const cw = hasSide ? (W - 2 * M) * 0.6 : W - 2 * M;
        const codeLines = esc(s.code).split("\n");
        const ch = s.caption ? CONTENT_H - 0.6 : CONTENT_H;
        const fsz = fitFont(codeLines, cw - 0.5, ch - 0.7, 16, 9, 1.3, 0.6);
        slide.addShape(pres.ShapeType.roundRect, { x: M, y: CONTENT_Y, w: cw, h: ch, rectRadius: 0.1, fill: { color: T.dk1 }, line: { color: T.dk1 } });
        slide.addText(esc(s.language || "code"), { x: M + 0.25, y: CONTENT_Y + 0.12, w: 3, h: 0.3, fontSize: 10, bold: true, color: T.accent1, isTextBox: true, margin: 0 });
        slide.addText(codeLines.map((l, k) => ({ text: l || " ", options: { breakLine: k < codeLines.length - 1 } })), { x: M + 0.25, y: CONTENT_Y + 0.5, w: cw - 0.5, h: ch - 0.65, fontFace: "Courier New", fontSize: fsz, color: T.lt1, valign: "top", isTextBox: true, margin: 0, paraSpaceAfter: 0 });
        if (hasSide) {
          const sx = M + cw + 0.35, sw = W - M - sx;
          const fs = fitFont(s.explain, sw - 0.2, ch, 17, 12, 1.35);
          slide.addText(bulletRuns(s.explain, { fontSize: fs, space: 8 }), { x: sx, y: CONTENT_Y, w: sw, h: ch, valign: "top", isTextBox: true, margin: 0.05 });
        }
        if (s.caption) slide.addText(esc(s.caption), { x: M, y: CONTENT_Y + ch + 0.1, w: W - 2 * M, h: 0.45, fontSize: 12, italic: true, color: T.accent6, isTextBox: true, margin: 0 });
        break;
      }
      // ------------------------------------------------------------------ stats
      case "stat": {
        slide = pres.addSlide({ masterName: "TINT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const stats = s.stats || [];
        const n = stats.length, gap = 0.4, sw = (W - 2 * M - gap * (n - 1)) / n;
        for (let k = 0; k < n; k++) {
          const x = M + k * (sw + gap);
          card(slide, x, CONTENT_Y + 0.4, sw, 3.4, T.lt1);
          slide.addText(esc(stats[k].value), { x, y: CONTENT_Y + 0.7, w: sw, h: 1.5, align: "center", valign: "middle", fontSize: fitFont(stats[k].value, sw - 0.3, 1.4, 56, 28, 1.1, 0.6), bold: true, color: T.accent1 === "F2C811" ? T.accent2 : T.accent1, isTextBox: true, margin: 0 });
          slide.addText(esc(stats[k].label), { x: x + 0.2, y: CONTENT_Y + 2.3, w: sw - 0.4, h: 1.3, align: "center", valign: "top", fontSize: fitFont(stats[k].label, sw - 0.5, 1.2, 15, 11), color: T.dk1, isTextBox: true, margin: 0 });
        }
        if (s.caption) slide.addText(esc(s.caption), { x: M, y: CONTENT_Y + 4.1, w: W - 2 * M, h: 0.8, fontSize: 14, italic: true, color: T.dk2, align: "center", isTextBox: true, margin: 0 });
        break;
      }
      // ------------------------------------------------------------------ big idea
      case "big_idea": {
        slide = pres.addSlide({ masterName: "DARK", sectionTitle: section });
        slide.addText("“", { x: M, y: 0.8, w: 1.5, h: 1.5, fontSize: 96, bold: true, color: T.accent1, isTextBox: true, margin: 0 });
        slide.addText(esc(s.text), { x: M + 0.2, y: 2.0, w: W - 2 * M - 0.4, h: 3.0, fontSize: fitFont(s.text, W - 2 * M - 0.6, 2.9, 36, 22, 1.25), bold: true, color: T.lt1, valign: "middle", isTextBox: true, margin: 0 });
        if (s.attribution) slide.addText("— " + esc(s.attribution), { x: M + 0.2, y: 5.2, w: W - 2 * M, h: 0.6, fontSize: 16, color: T.lt2, italic: true, isTextBox: true, margin: 0 });
        break;
      }
      // ------------------------------------------------------------------ demo
      case "demo": {
        slide = pres.addSlide({ masterName: "TINT", sectionTitle: section });
        slide.addText((/^demo\b/i.test(s.title) ? "" : "Demo: ") + esc(s.title), { placeholder: "title" });
        const steps = s.steps || [];
        const lw = (W - 2 * M) * 0.6;
        const rowH = Math.min(0.75, CONTENT_H / Math.max(steps.length, 1));
        for (let k = 0; k < steps.length; k++) {
          const y = CONTENT_Y + k * rowH;
          slide.addShape(pres.ShapeType.triangle, { x: M + 0.05, y: y + rowH / 2 - 0.14, w: 0.26, h: 0.28, rotate: 90, fill: { color: T.accent1 }, line: { color: T.accent1 } });
          slide.addText(esc(steps[k]), { x: M + 0.5, y, w: lw - 0.6, h: rowH, fontSize: fitFont(steps[k], lw - 0.7, rowH - 0.05, 18, 13), color: T.dk1, valign: "middle", isTextBox: true, margin: 0 });
        }
        const sx = M + lw + 0.3, sw = W - M - sx;
        card(slide, sx, CONTENT_Y, sw, Math.min(CONTENT_H, 3.8), T.lt1);
        await circleIcon(slide, sx + 0.3, CONTENT_Y + 0.3, 0.6, "FaEye", T.accent3, T.lt1);
        slide.addText("What to watch for", { x: sx + 1.05, y: CONTENT_Y + 0.3, w: sw - 1.3, h: 0.6, fontSize: 16, bold: true, color: T.dk1, valign: "middle", isTextBox: true, margin: 0 });
        const watch = s.watch_for || [];
        slide.addText(bulletRuns(watch, { fontSize: fitFont(watch, sw - 0.6, 2.6, 15, 12, 1.3), space: 6 }), { x: sx + 0.3, y: CONTENT_Y + 1.05, w: sw - 0.6, h: Math.min(CONTENT_H, 3.8) - 1.25, valign: "top", isTextBox: true, margin: 0 });
        break;
      }
      // ------------------------------------------------------------------ quiz (+ answer slide)
      case "quiz": {
        const opts = s.options || [];
        const letters = ["A", "B", "C", "D", "E"];
        for (const reveal of [false, true]) {
          if (reveal && s.answer == null) break;
          slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
          slide.addText(reveal ? "Check your understanding: answer" : "Check your understanding", { placeholder: "title" });
          slide.addText(esc(s.question), { x: M, y: CONTENT_Y, w: W - 2 * M, h: 1.2, fontSize: fitFont(s.question, W - 2 * M, 1.15, 22, 16), bold: true, color: T.dk1, valign: "top", isTextBox: true, margin: 0 });
          const rowH = Math.min(0.85, (CONTENT_H - 1.4) / Math.max(opts.length, 1));
          opts.forEach((o, k) => {
            const y = CONTENT_Y + 1.35 + k * rowH;
            const isAns = reveal && k === s.answer;
            slide.addShape(pres.ShapeType.roundRect, { x: M, y: y + 0.05, w: W - 2 * M, h: rowH - 0.12, rectRadius: 0.1, fill: { color: isAns ? T.accent4 : T.lt2 }, line: { color: isAns ? T.accent4 : T.lt2 } });
            slide.addText(letters[k], { x: M + 0.2, y: y + 0.05, w: 0.6, h: rowH - 0.12, fontSize: 18, bold: true, color: isAns ? T.lt1 : T.accent3, valign: "middle", isTextBox: true, margin: 0 });
            slide.addText(esc(o), { x: M + 0.9, y: y + 0.05, w: W - 2 * M - 1.1, h: rowH - 0.12, fontSize: fitFont(o, W - 2 * M - 1.2, rowH - 0.2, 18, 13), color: isAns ? T.lt1 : T.dk1, valign: "middle", isTextBox: true, margin: 0 });
          });
          if (reveal) slide.addNotes(esc(s.explanation || s.notes || "") + (s.explanation ? "" : "\n\nThe correct answer is highlighted."));
          else addNotes(slide, s, i);
        }
        continue; // notes already handled
      }
      // ------------------------------------------------------------------ lab hand-off
      case "lab": {
        slide = pres.addSlide({ masterName: "DARK", sectionTitle: section });
        slide.addShape(pres.ShapeType.roundRect, { x: M, y: 0.9, w: 2.4, h: 0.55, rectRadius: 0.27, fill: { color: T.accent2 }, line: { color: T.accent2 } });
        slide.addText("HANDS-ON LAB", { x: M, y: 0.9, w: 2.4, h: 0.55, align: "center", valign: "middle", fontSize: 13, bold: true, color: T.lt1, isTextBox: true, margin: 0 });
        slide.addText(esc(s.title), { x: M, y: 1.6, w: W - 2 * M, h: 1.0, fontSize: fitFont(s.title, W - 2 * M, 0.95, 36, 24), bold: true, color: T.lt1, valign: "middle", isTextBox: true, margin: 0 });
        if (s.summary) slide.addText(esc(s.summary), { x: M, y: 2.65, w: W - 2 * M, h: 0.8, fontSize: fitFont(s.summary, W - 2 * M, 0.75, 18, 14), color: T.lt2, valign: "top", isTextBox: true, margin: 0 });
        const tasks = s.tasks || [];
        const lw = (W - 2 * M) * 0.62;
        const rowH = Math.min(0.55, 3.0 / Math.max(tasks.length, 1));
        tasks.forEach((t, k) => {
          const y = 3.55 + k * rowH;
          slide.addShape(pres.ShapeType.rect, { x: M, y: y + 0.1, w: 0.3, h: 0.3, fill: { color: T.dk1 }, line: { color: T.accent1, width: 1.5 } });
          slide.addText(esc(t), { x: M + 0.5, y, w: lw - 0.5, h: rowH, fontSize: fitFont(t, lw - 0.6, rowH - 0.05, 16, 12), color: T.lt1, valign: "middle", isTextBox: true, margin: 0 });
        });
        const sx = M + lw + 0.4, sw = W - M - sx;
        slide.addShape(pres.ShapeType.roundRect, { x: sx, y: 3.55, w: sw, h: 2.9, rectRadius: 0.12, fill: { color: T.dk2 }, line: { color: T.dk2 } });
        const meta = [["Duration", s.duration || "60–90 min"], ["Deliverable", s.deliverable || "Saved file for the next module"], ["Files", s.files || "shared-data/data/L1-core"]];
        meta.forEach(([k, v], j) => {
          slide.addText([{ text: k.toUpperCase(), options: { fontSize: 10, bold: true, color: T.accent1, breakLine: true } }, { text: esc(v), options: { fontSize: fitFont(v, sw - 0.6, 0.6, 14, 10), color: T.lt1 } }], { x: sx + 0.3, y: 3.75 + j * 0.9, w: sw - 0.6, h: 0.85, valign: "top", isTextBox: true, margin: 0 });
        });
        break;
      }
      // ------------------------------------------------------------------ diagrams
      case "diagram_flow": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const boxes = s.boxes || [];
        const n = boxes.length;
        const arrowW = 0.5, gap = 0.2;
        const bw = (W - 2 * M - (n - 1) * (arrowW + 2 * gap)) / n;
        const bh = 1.7, by = CONTENT_Y + 0.5;
        const accents = [T.accent1, T.accent2, T.accent3, T.accent4, T.accent5, T.dk2];
        for (let k = 0; k < n; k++) {
          const b = boxes[k];
          const x = M + k * (bw + arrowW + 2 * gap);
          slide.addShape(pres.ShapeType.roundRect, { x, y: by, w: bw, h: bh, rectRadius: 0.12, fill: { color: accents[k % accents.length] }, line: { color: accents[k % accents.length] } });
          const dark = accents[k % accents.length] === T.accent1 && spec.course === "powerbi";
          const png = await iconPng(b.icon, dark ? T.dk1 : T.lt1, 256);
          if (png) slide.addImage({ data: png, x: x + bw / 2 - 0.3, y: by + 0.2, w: 0.6, h: 0.6 });
          slide.addText(esc(b.label), { x: x + 0.1, y: by + (png ? 0.85 : 0.2), w: bw - 0.2, h: png ? 0.75 : bh - 0.4, align: "center", valign: "middle", fontSize: fitFont(b.label, bw - 0.3, 0.7, 16, 11), bold: true, color: dark ? T.dk1 : T.lt1, isTextBox: true, margin: 0 });
          if (b.text) slide.addText(esc(b.text), { x, y: by + bh + 0.2, w: bw, h: CONTENT_H - bh - 0.8, align: "center", valign: "top", fontSize: fitFont(b.text, bw, CONTENT_H - bh - 0.9, 15, 12), color: C.text1, isTextBox: true, margin: 0 });
          if (k < n - 1) slide.addShape(pres.ShapeType.rightArrow, { x: x + bw + gap, y: by + bh / 2 - 0.22, w: arrowW, h: 0.44, fill: { color: T.accent6 }, line: { color: T.accent6 } });
        }
        if (s.caption) slide.addText(esc(s.caption), { x: M, y: H - 0.95, w: W - 2 * M, h: 0.4, fontSize: 12, italic: true, color: T.accent6, isTextBox: true, margin: 0 });
        break;
      }
      case "diagram_star": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const cx = W / 2, cy = CONTENT_Y + CONTENT_H / 2;
        const cw = 2.6, chh = 1.3;
        const sats = s.satellites || [];
        const rx = 4.2, ry = 2.1;
        sats.forEach((sat, k) => {
          const ang = -Math.PI / 2 + (k * 2 * Math.PI) / sats.length;
          const x = cx + rx * Math.cos(ang), y = cy + ry * Math.sin(ang);
          slide.addShape(pres.ShapeType.line, { x: Math.min(cx, x), y: Math.min(cy, y), w: Math.abs(x - cx) || 0.01, h: Math.abs(y - cy) || 0.01, flipH: (x - cx) * (y - cy) < 0, line: { color: T.accent6, width: 1.5 } });
        });
        sats.forEach((sat, k) => {
          const ang = -Math.PI / 2 + (k * 2 * Math.PI) / sats.length;
          const x = cx + rx * Math.cos(ang), y = cy + ry * Math.sin(ang);
          const sw2 = 2.3, sh = 1.0;
          slide.addShape(pres.ShapeType.roundRect, { x: x - sw2 / 2, y: y - sh / 2, w: sw2, h: sh, rectRadius: 0.1, fill: { color: T.lt2 }, line: { color: T.accent3, width: 1.5 } });
          const label = typeof sat === "string" ? sat : sat.label;
          const sub = typeof sat === "string" ? "" : sat.text || "";
          slide.addText([{ text: esc(label), options: { bold: true, fontSize: 14, breakLine: !!sub } }, ...(sub ? [{ text: esc(sub), options: { fontSize: 10, color: T.accent6 } }] : [])], { x: x - sw2 / 2 + 0.1, y: y - sh / 2, w: sw2 - 0.2, h: sh, align: "center", valign: "middle", color: T.dk1, isTextBox: true, margin: 0 });
        });
        slide.addShape(pres.ShapeType.roundRect, { x: cx - cw / 2, y: cy - chh / 2, w: cw, h: chh, rectRadius: 0.12, fill: { color: T.dk2 }, line: { color: T.dk2 } });
        slide.addText([{ text: esc(s.center.label || s.center), options: { bold: true, fontSize: 16, breakLine: !!s.center.text } }, ...(s.center.text ? [{ text: esc(s.center.text), options: { fontSize: 11, color: T.lt2 } }] : [])], { x: cx - cw / 2 + 0.1, y: cy - chh / 2, w: cw - 0.2, h: chh, align: "center", valign: "middle", color: T.lt1, isTextBox: true, margin: 0 });
        if (s.caption) slide.addText(esc(s.caption), { x: M, y: H - 0.95, w: W - 2 * M, h: 0.4, fontSize: 12, italic: true, color: T.accent6, isTextBox: true, margin: 0 });
        break;
      }
      case "diagram_layers": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const layers = s.layers || [];
        const n = layers.length, gap = 0.15;
        const lh = (CONTENT_H - gap * (n - 1)) / n;
        const shades = [T.dk2, T.accent3, T.accent2, T.accent4, T.accent5, T.accent1];
        layers.forEach((l, k) => {
          const y = CONTENT_Y + k * (lh + gap);
          const fill = shades[k % shades.length];
          const dark = fill === T.accent1 && spec.course === "powerbi";
          slide.addShape(pres.ShapeType.roundRect, { x: M, y, w: W - 2 * M, h: lh, rectRadius: 0.1, fill: { color: fill }, line: { color: fill } });
          slide.addText(esc(l.label), { x: M + 0.3, y, w: 3.2, h: lh, fontSize: fitFont(l.label, 3.1, lh - 0.1, 18, 12), bold: true, color: dark ? T.dk1 : T.lt1, valign: "middle", isTextBox: true, margin: 0 });
          const items = l.items || (l.text ? [l.text] : []);
          slide.addText(items.map(t => esc(t)).join("   ·   "), { x: M + 3.6, y, w: W - 2 * M - 3.9, h: lh, fontSize: fitFont(items.join("   ·   "), W - 2 * M - 4.0, lh - 0.1, 15, 11), color: dark ? T.dk1 : T.lt1, valign: "middle", isTextBox: true, margin: 0 });
        });
        break;
      }
      // ------------------------------------------------------------------ image placeholder (UI tours)
      case "image": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title), { placeholder: "title" });
        const hasSide = !!(s.bullets && s.bullets.length);
        const iw = hasSide ? (W - 2 * M) * 0.6 : W - 2 * M;
        slide.addShape(pres.ShapeType.rect, { x: M, y: CONTENT_Y, w: iw, h: CONTENT_H, fill: { color: T.lt2 }, line: { color: T.accent6, dashType: "dash", width: 1 } });
        slide.addText([{ text: "Screenshot placeholder", options: { bold: true, breakLine: true } }, { text: esc(s.image), options: { fontSize: 12 } }], { x: M + 0.3, y: CONTENT_Y + 0.3, w: iw - 0.6, h: CONTENT_H - 0.6, fontSize: 14, color: T.accent6, align: "center", valign: "middle", isTextBox: true, margin: 0 });
        if (hasSide) {
          const sx = M + iw + 0.35, sw = W - M - sx;
          slide.addText(bulletRuns(s.bullets, { fontSize: fitFont(s.bullets, sw - 0.2, CONTENT_H, 18, 13, 1.35), space: 8 }), { x: sx, y: CONTENT_Y, w: sw, h: CONTENT_H, valign: "top", isTextBox: true, margin: 0.05 });
        }
        break;
      }
      // ------------------------------------------------------------------ summary
      case "summary": {
        slide = pres.addSlide({ masterName: "TINT", sectionTitle: section });
        slide.addText(esc(s.title || "Key takeaways"), { placeholder: "title" });
        const items = s.bullets || [];
        const rowH = Math.min(0.95, CONTENT_H / Math.max(items.length, 1));
        for (let k = 0; k < items.length; k++) {
          const y = CONTENT_Y + k * rowH;
          await circleIcon(slide, M, y + rowH / 2 - 0.25, 0.5, "FaCheck", T.accent4, T.lt1, "✓");
          slide.addText(esc(items[k]), { x: M + 0.75, y, w: W - 2 * M - 0.8, h: rowH, fontSize: fitFont(items[k], W - 2 * M - 0.9, rowH - 0.1, 20, 14), color: T.dk1, valign: "middle", isTextBox: true, margin: 0 });
        }
        break;
      }
      // ------------------------------------------------------------------ resources
      case "resources": {
        slide = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
        slide.addText(esc(s.title || "Further reading"), { placeholder: "title" });
        const links = s.links || [];
        const rowH = Math.min(0.8, CONTENT_H / Math.max(links.length, 1));
        links.forEach((l, k) => {
          const y = CONTENT_Y + k * rowH;
          const label = typeof l === "string" ? l : l.label;
          const url = typeof l === "string" ? "" : l.url || "";
          slide.addText([{ text: esc(label), options: { bold: true, color: T.dk1, breakLine: !!url } }, ...(url ? [{ text: url, options: { fontSize: 12, color: T.accent3, hyperlink: { url } } }] : [])], { x: M, y, w: W - 2 * M, h: rowH, fontSize: 16, valign: "middle", isTextBox: true, margin: 0 });
        });
        break;
      }
      // ------------------------------------------------------------------ closing
      case "closing": {
        slide = pres.addSlide({ masterName: "DARK", sectionTitle: section });
        slide.addText(esc(s.title || "Next up"), { placeholder: "title" });
        slide.addText(esc(s.text || ""), { placeholder: "body" });
        const png = await iconPng("FaArrowRight", T.accent1, 256);
        if (png) slide.addImage({ data: png, x: M, y: 1.0, w: 0.9, h: 0.9 });
        break;
      }
      default:
        warnings.push(`slide ${i + 1}: unknown type "${s.type}" — skipped`);
        continue;
    }
    addNotes(slide, s, i);
  }

  await pres.writeFile({ fileName: outPath });
  await applyTheme(outPath, { name: theme.name, headFontFace: theme.headFontFace, bodyFontFace: theme.bodyFontFace, colors: theme.colors });
  try { require("child_process").execFileSync("zip", ["-dq", outPath, "*/"], { stdio: "ignore" }); } catch (e) { /* no folder entries */ }
  return { slides: spec.slides.length, warnings };
}

if (require.main === module) {
  const [specPath, out] = process.argv.slice(2);
  if (!specPath) { console.error("usage: build_deck.js deck.json [out.pptx]"); process.exit(1); }
  const outPath = out || path.join(path.dirname(specPath), path.basename(specPath, ".json") + ".pptx");
  build(specPath, outPath).then(r => {
    console.log(`wrote ${outPath} (${r.slides} spec slides)`);
    r.warnings.forEach(w => console.warn("  warn:", w));
  }).catch(e => { console.error(e); process.exit(1); });
}
module.exports = { build };
