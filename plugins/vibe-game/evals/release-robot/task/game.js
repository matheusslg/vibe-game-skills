// A small adventure on a grid. One Game is one level. move() and act() are what the keys do; the screen calls tick() 10 times a second, also when nobody presses anything.
const LEVELS = require("./levels.js");
class Game {
  constructor(n = 0) {
    this.level = LEVELS[n]; this.map = this.level.map.trim().split("\n"); this.step = 0; this.time = 0; this.key = this.lamp = this.open = false;
    this.map.forEach((r, y) => { if (r.includes("S")) { this.x = r.indexOf("S"); this.y = y; } });
  }
  at(x, y) { return this.map[y][x]; }
  walkable(x, y) { const c = this.at(x, y); return !(c === "#" || (c === "D" && !this.open) || (c === "~" && !this.lamp)); }
  move(dx, dy) { if (Math.abs(dx) + Math.abs(dy) === 1 && this.walkable(this.x + dx, this.y + dy)) { this.x += dx; this.y += dy; return true; } return false; }
  near(c) { for (let y = -1; y <= 1; y++) for (let x = -1; x <= 1; x++) if ((this.map[this.y + y] || "")[this.x + x] === c) return true; return false; }
  act() {
    const want = this.level.steps[this.step];
    if (want === "talk" && this.near("N")) this.next();
    else if (want === "lamp" && this.near("L")) { this.lamp = true; this.next(); }
    else if (want === "key" && this.near("K")) { this.key = true; this.next(); }
    else if (want === "door" && this.near("D") && this.key) { this.open = true; this.next(); }
    else if (want === "boat" && this.near("B")) this.next();
  }
  next() { this.step++; }
  tick() { this.time++; }
  get finished() { return this.step >= this.level.steps.length; }
}
module.exports = { Game, LEVELS };
