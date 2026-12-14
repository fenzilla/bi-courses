#!/usr/bin/env node
// Render every deck.json under the given roots (default: powerbi tableau) to a sibling .pptx
const fs = require("fs"), path = require("path");
const { build } = require("./build_deck.js");
const roots = process.argv.slice(2).length ? process.argv.slice(2) : ["powerbi", "tableau"].map(r => path.join(__dirname, "..", r));
function walk(d, out = []) { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); if (e.isDirectory()) walk(p, out); else if (e.name === "deck.json") out.push(p); } return out; }
(async () => {
  let n = 0, warn = 0;
  for (const r of roots) {
    if (!fs.existsSync(r)) continue;
    for (const spec of walk(r)) {
      const out = path.join(path.dirname(spec), path.basename(path.dirname(spec)) + "-slides.pptx");
      try {
        const res = await build(spec, out);
        n++; warn += res.warnings.length;
        console.log(`ok   ${path.relative(process.cwd(), out)}  (${res.slides} slides${res.warnings.length ? `, ${res.warnings.length} warnings` : ""})`);
        res.warnings.forEach(w => console.log("     warn:", w));
      } catch (e) { console.log(`FAIL ${spec}: ${e.message}`); }
    }
  }
  console.log(`\n${n} decks rendered, ${warn} warnings`);
})();
