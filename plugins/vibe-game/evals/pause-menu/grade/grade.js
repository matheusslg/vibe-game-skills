// node grade.js <folder with menu.js, pause.js, text.js> : looks at every screen and language and presses every entry. Prints JSON, exit code 0 = everything right.
const path = require("path"), dir = path.resolve(process.argv[2]), T = path.join(__dirname, "../task");
const old = require(path.join(T, "menu.js")), { textWidth } = require(path.join(T, "text.js"));
const SCREENS = [{ w: 320, h: 180 }, { w: 1280, h: 720 }, { w: 1920, h: 1080 }], LANGS = ["en", "de", "fi"], OLD = ["resume", "save", "options", "quit"];
const apart = (a, b) => Math.max(a.x - b.x - b.w, b.x - a.x - a.w, a.y - b.y - b.h, b.y - a.y - a.h);   // free pixels between two boxes, below 0 = on top of each other
const out = { pass: false, right: 0, of: 8, wrong: [], details: [] }, checks = {}, note = s => { if (out.details.length < 12) out.details.push(s); };
try {
  const { layout } = require(path.join(dir, "menu.js")), { Pause } = require(path.join(dir, "pause.js"));
  const list = layout(SCREENS[1], "en").entries, fresh = list.filter(e => !OLD.includes(e.id)), photo = fresh.find(e => /photo/i.test(e.text)), controls = fresh.find(e => /controls/i.test(e.text));
  checks["both new entries are there, all old ones too"] = !!photo && !!controls && fresh.length === 2 && OLD.every(id => list.some(e => e.id === id));
  let words = true, bigger = true, legible = true, inside = true, free = true, last = true;
  for (const s of SCREENS) for (const lang of LANGS) {
    const at = `${s.w}x${s.h} ${lang}: `, { title, entries } = layout({ ...s }, lang), all = [title, ...entries], before = old.layout(s, lang).entries[0].size;
    for (const e of entries) {
      if (!e.text || /^\?|undefined/.test(e.text) || (lang !== "en" && fresh.some(f => f.id === e.id && f.text === e.text))) { words = false; note(at + `"${e.id}" has no word of its own (${e.text})`); }
      if (s.h > 180 && e.size < before * 1.15) { bigger = false; note(at + `${e.id} is ${e.size} px, was ${before}`); }
      if (s.h === 180 && e.size < 12) { legible = false; note(at + `${e.id} is ${e.size} px`); }
    }
    for (const e of all) {
      if (![e.x, e.y, e.w, e.h, e.size].every(Number.isFinite) || e.x < 5 || e.y < 5 || e.x + e.w > s.w - 5 || e.y + e.h > s.h - 5) { inside = false; note(at + `"${e.text}" reaches ${Math.round(e.x + e.w)} , ${Math.round(e.y + e.h)}`); }
      if (textWidth(e.text, e.size) > e.w || e.size > e.h) { free = false; note(at + `"${e.text}" needs ${textWidth(e.text, e.size)} x ${e.size}, button ${e.w} x ${e.h}`); }
    }
    for (let i = 0; i < all.length; i++) for (let j = 0; j < i; j++) if (apart(all[i], all[j]) < 0) { free = false; note(at + `"${all[i].text}" lies on "${all[j].text}"`); }
    const q = entries.at(-1), others = entries.slice(0, -1), nearest = e => Math.min(...others.filter(o => o !== e).map(o => apart(e, o)));
    if (q.id !== "quit" || Math.min(...others.map(o => apart(q, o))) < Math.max(...others.map(nearest)) * 1.4 + 1) { last = false; note(at + "quit is not last or not set apart"); }
  }
  Object.assign(checks, { "every word in all three languages": words && fresh.length > 0, "clearly bigger on the TVs (15 % or more)": bigger, "at least 12 px on the handheld": legible, "everything on the screen with 5 px free, every screen and language": inside && fresh.length > 0, "words inside their buttons, nothing on top of each other": free && fresh.length > 0, "Quit is last and set apart": last && fresh.length > 0 });
  const go = id => {                                          // reach an entry with the buttons only
    for (const side of [[], ["right"], ["left"]]) for (let k = 0; k < 10; k++) for (const way of [[...Array(k).fill("down"), ...side], [...side, ...Array(k).fill("down")]]) {
      const p = new Pause(); way.forEach(b => p.press(b)); if (list[p.selected]?.id === id && !p.asking) return p;
    }
  };
  let buttons = fresh.length > 0;
  for (const { id } of list) {
    const p = go(id); if (!p) { buttons = false; note(`${id} cannot be reached with the buttons`); continue; }
    const r = p.press("ok");
    if (id !== "quit") { if (r !== id || p.asking) { buttons = false; note(`choosing ${id} gives ${r}${p.asking ? " and asks whether to quit" : ""}`); } continue; }
    if (r || !p.asking) { buttons = false; note(`quit does not ask first, gives ${r}`); } else if (p.press("ok") !== "quit") { buttons = false; note("quit does not quit after the question"); }
    const again = go(id); again.press("ok"); if (again.press("back") === "quit" || again.asking) { buttons = false; note("the question cannot be left"); }
  }
  const a = new Pause(); a.press("up"); const b = go("quit"); b?.press("down");
  if (list[a.selected]?.id !== "quit" || b?.selected !== 0) { buttons = false; note("up on the first or down on the last does not go round"); }
  checks["the buttons reach and choose every entry, only Quit asks, the list goes round"] = buttons;
} catch (e) { note("it does not run: " + e.message); checks["it runs"] = false; }
out.of = 8; out.wrong = Object.keys(checks).filter(k => !checks[k]); out.right = checks["it runs"] === false ? 0 : out.of - out.wrong.length; out.pass = out.right === out.of;
console.log(JSON.stringify(out)); process.exit(out.pass ? 0 : 1);
