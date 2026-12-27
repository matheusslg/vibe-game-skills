// A small adventure on a grid. # wall, D door (needs the key), other letters are things. act() uses whatever is next to you.
const MAP = `
##########################
#S....#.....#....K.#.....#
#.....#.....#......#.....#
#..N..+..L..D......+..B..#
#.....#.....#......#.....#
##########################`.trim().split("\n");
const STEPS = ["talk", "lamp", "key", "door", "boat"];
class Game {
  constructor() { this.step = 0; this.key = false; this.lamp = false; this.open = false; MAP.forEach((r, y) => { if (r.includes("S")) { this.x = r.indexOf("S"); this.y = y; } }); }
  at(x, y) { return MAP[y][x]; }
  walkable(x, y) { const c = this.at(x, y); return !(c === "#" || (c === "D" && !this.open)); }
  move(dx, dy) { if (this.walkable(this.x + dx, this.y + dy)) { this.x += dx; this.y += dy; return true; } return false; }
  near(c) { for (let y = -1; y <= 1; y++) for (let x = -1; x <= 1; x++) if (this.at(this.x + x, this.y + y) === c) return true; return false; }
  act() {
    const want = STEPS[this.step];
    if (want === "talk" && this.near("N")) this.next();
    else if (want === "lamp" && this.near("L")) { this.lamp = true; this.next(); }
    else if (want === "key" && this.near("K")) { this.key = true; this.next(); }
    else if (want === "door" && this.near("D") && this.key) { this.open = true; this.next(); }
    else if (want === "boat" && this.near("B")) this.next();
  }
  next() { this.step++; }
  get finished() { return this.step >= STEPS.length; }
}
module.exports = { Game, STEPS, MAP };
