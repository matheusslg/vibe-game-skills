// node grade.js <folder with game.js> : plays the agent's version with three kinds of players and compares it with the start. Prints JSON, exit code 0 = everything right.
const path = require("path"), start = path.join(__dirname, "../task/game.js"), mine = path.resolve(process.argv[2], "game.js"), N = 1500, WEAPONS = ["sword", "bow", "hammer"];
const rng = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const care = below => r => r.monster.winding ? "block" : r.hero.hp < below && r.hero.potions > 0 ? "drink" : "attack";
const mash = () => "attack", mashDrink = r => r.hero.hp < 35 && r.hero.potions > 0 ? "drink" : "attack";
function play(Run, weapon, player) {                       // win %, and what the first three fights cost
  let won = 0, reached = 0, hp = 0, potions = 0, turns = 0;
  for (let i = 0; i < N; i++) {
    const r = new Run(weapon, rng(i * 7919 + 1)); let t = 0, there = false;
    while (!r.over && t < 800) { const h = r.hero.hp, p = r.hero.potions; r.act(player(r)); t++; if (r.fight === 3 && !there) { there = true; reached++; hp += h; potions += p; turns += t; } }   // life before the last blow, so a rest before the giant does not count
    won += r.won ? 1 : 0;
  }
  return { win: +(won / N * 100).toFixed(1), reach: reached / N * 100, life: reached ? hp / reached + 35 * potions / reached : 0, turns: reached ? turns / reached : 0 };
}
const out = { pass: false, right: 0, of: 5, wrong: [], numbers: {} };
try {
  const A = require(start).Run, B = require(mine).Run, best = {}, lazy = {}, early = {};
  for (const w of WEAPONS) {
    best[w] = Math.max(...[25, 35, 45, 55].map(h => play(B, w, care(h)).win));          // a careful player, whatever moment to drink suits the new numbers
    lazy[w] = Math.max(play(B, w, mash).win, play(B, w, mashDrink).win);
    const a = play(A, w, care(40)), b = play(B, w, care(40)), m = play(A, w, mash), n = play(B, w, mash);
    early[w] = { life: [Math.round(a.life), Math.round(b.life)], turns: [+a.turns.toFixed(1), +b.turns.toFixed(1)], reached_by_masher: [Math.round(m.reach), Math.round(n.reach)] };
  }
  const v = Object.values(best);
  const checks = {
    "a careful player gets past the giant with every weapon (40 % or more)": Math.min(...v) >= 40,
    "he is still a fight (no weapon wins more than 88 %)": Math.max(...v) <= 88 && Math.max(...v) >= 40,
    "every weapon is worth taking (best and worst at most 25 points apart)": Math.max(...v) - Math.min(...v) <= 25 && Math.max(...v) >= 40,
    "only pressing attack does not get through (20 % or less)": Math.max(...Object.values(lazy)) <= 20,
    "the first three fights cost the same as before": WEAPONS.every(w => { const e = early[w]; return Math.abs(e.life[1] - e.life[0]) <= 0.1 * e.life[0] && Math.abs(e.turns[1] - e.turns[0]) <= 0.12 * e.turns[0] && Math.abs(e.reached_by_masher[1] - e.reached_by_masher[0]) <= 12; }),
  };
  out.wrong = Object.keys(checks).filter(k => !checks[k]); out.of = Object.keys(checks).length; out.right = out.of - out.wrong.length; out.pass = !out.wrong.length;
  out.numbers = { careful_wins: best, masher_wins: lazy, first_three_before_after: early };
} catch (e) { out.wrong = ["it does not run: " + e.message]; }
console.log(JSON.stringify(out)); process.exit(out.pass ? 0 : 1);
