// Small platform game, logic only. One step = 1/60 s. Units: pixels, one tile = 32 px. y grows downwards.
// step(input) and the fields of `p` are used by the drawing code and the level editor: keep their names and meaning.
const T = 32, DT = 1 / 60, W = 24, H = 30, E = 0.001;
const RUN = 230, ACCEL = 1100, GRAVITY = 900, JUMP = 470;

class Game {
  constructor(level) {
    this.rows = level.trim().split("\n"); this.frame = 0; this.dead = false; this.won = false; this.press = 0;
    const y = this.rows.findIndex(r => r.includes("S")), x = this.rows[y].indexOf("S");
    this.p = { x: x * T, y: (y + 1) * T - H, vx: 0, vy: 0, onGround: true };
  }
  tile(x, y) { const r = this.rows[Math.floor(y / T)]; return r ? r[Math.floor(x / T)] : undefined; }
  solid(x, y) { for (const [a, b] of [[0, 0], [W - E, 0], [0, H - E], [W - E, H - E]]) if (this.tile(x + a, y + b) === "#") return true; return false; }
  step({ left = false, right = false, jump = false } = {}) {
    if (this.dead || this.won) return;
    this.frame++;
    const p = this.p, want = (right - left) * RUN;
    p.vx += Math.max(-ACCEL * DT, Math.min(ACCEL * DT, want - p.vx));
    this.press = this.press * 0.7 + (jump ? 0.3 : 0);          // smooths a noisy button
    if (this.press > 0.85 && p.onGround) { p.vy = -JUMP; p.onGround = false; }
    p.vy += GRAVITY * DT;
    const nx = p.x + p.vx * DT; if (this.solid(nx, p.y)) p.vx = 0; else p.x = nx;
    const ny = p.y + p.vy * DT; p.onGround = false;
    if (this.solid(p.x, ny)) { if (p.vy > 0) { p.y = Math.floor((ny + H - E) / T) * T - H; p.onGround = true; } p.vy = 0; } else p.y = ny;
    if (p.y > this.rows.length * T) this.dead = true;
    if (this.tile(p.x + W / 2, p.y + H / 2) === "G") this.won = true;
  }
}
module.exports = { Game, T, W, H, DT };
