const { text } = require("./text.js");
const ENTRIES = ["resume", "save", "options", "quit"];

function layout(screen, lang) {
  const size = Math.round(8 + screen.h * 0.028), row = Math.round(size * 1.5), gap = Math.round(size * 0.3);
  const w = Math.round(screen.w * 0.4), x = Math.round((screen.w - w) / 2);
  const big = Math.round(size * 1.4);
  let y = Math.round(screen.h * 0.05);
  const title = { text: text("title", lang), x, y, w, h: big, size: big };
  y += big + gap;
  const entries = ENTRIES.map((id, i) => {
    if (i === 3) y += gap * 2;
    const entry = { id, text: text(id, lang), x, y, w, h: row, size };
    y += row + gap;
    return entry;
  });
  return { title, entries };
}
module.exports = { ENTRIES, layout };
