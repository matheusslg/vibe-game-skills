// node grade.js <folder with hero.js> : walks the hero at several speeds and frame rates and looks at his feet from outside. Prints JSON, exit code 0 = everything right.
const path = require("path"), { Hero } = require(path.resolve(process.argv[2], "hero.js")), { Hero: Old } = require(path.join(__dirname, "../task/hero.js"));
const RATES = [30, 60, 144], STEADY = [0.5, 1.2, 1.8, 2.5], LOW = 0.02, GROUND = 0.01, HIP = new Old().pose().hip.y;   // HIP: how high the hip is in the start version
const RIDE = t => t < 0.5 ? 0 : t < 3 ? 1.4 : t < 5 ? 0.5 : t < 7.5 ? 2.2 : t < 8.2 ? 0.9 : t < 10 ? 1.7 : 0;   // the stick, always changing; stands from second 10
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
function walk(wanted, fps, seconds, from) {
  const h = new Hero(), o = new Old(), dt = 1 / fps, r = { slip: 0, moved: 0, grounded: 0, n: 0, bone: 0, under: 0, back: 0, jump: 0, way: 0, lift: [0, 0], low: [9, 9], passes: 0, distance: 0, hip: 0, drag: [0, 0], went: [0, 0] };
  let p = h.pose(), side = 0;
  for (let i = 1; i <= seconds * fps; i++) {
    const t = i * dt; h.update(dt, wanted(t)); o.update(dt, wanted(t)); const q = h.pose(), v = o.speed;
    r.way = Math.max(r.way, Math.abs(h.x - o.x), Math.abs(q.hip.x - o.x) - 0.15);
    let still = Infinity;
    q.legs.forEach((l, k) => {
      const was = p.legs[k].foot, f = l.foot, hx = f.x - q.hip.x, hy = f.y - q.hip.y, len = Math.hypot(hx, hy) || 1;
      r.bone = Math.max(r.bone, Math.abs(dist(q.hip, l.knee) - 0.45), Math.abs(dist(l.knee, f) - 0.45)); r.under = Math.max(r.under, -f.y, -l.knee.y);
      r.back = Math.max(r.back, ((l.knee.x - q.hip.x) * hy - (l.knee.y - q.hip.y) * hx) / len);        // how far the knee stands behind the line hip - foot
      r.jump = Math.max(r.jump, dist(f, was) / dt - (6 * v + 3), Math.abs(q.hip.y - p.hip.y) / dt - 2.5);
      if (f.y < LOW && was.y < LOW) still = Math.min(still, Math.abs(f.x - was.x));
      if (t > from) { const d = Math.abs(f.x - was.x); r.went[k] += d; if (f.y < GROUND && was.y < GROUND) r.drag[k] += d; }      // each foot by itself: how much of its way it makes on the ground
      if (t > from) { r.lift[k] = Math.max(r.lift[k], f.y); r.low[k] = Math.min(r.low[k], f.y); }
      if (!Object.values(f).concat(Object.values(l.knee)).every(Number.isFinite)) throw new Error("a joint is not a number");
    });
    if (t > from) { r.n++; if (v > 0.1) { r.hip += q.hip.y; r.walked = (r.walked || 0) + 1; } r.distance += v * dt; if (still < Infinity) { r.grounded++; r.slip += still; r.moved += v * dt; } const s = Math.sign(q.legs[0].foot.x - q.legs[1].foot.x); if (s && s !== side) { if (side) r.passes++; side = s; } }
    p = q;
  }
  r.slip = r.moved ? r.slip / r.moved : 1; r.grounded /= r.n; r.hip /= r.walked || 1; r.drag = r.drag.map((d, k) => r.went[k] ? d / r.went[k] : 1); r.end = p; r.stepLength = r.passes ? r.distance / r.passes : Infinity; return r;
}
const out = { pass: false, pass_without_standing: false, standing_still: false, right: 0, of: 10, wrong: [], numbers: { slip_percent: {}, drag_percent: {}, hip_percent_of_start: {}, step_length_m: {} } }, bad = {}, say = (k, v) => { (bad[k] ??= []).push(v); };
const K = { slip: "the foot on the ground stays where it is, at every steady speed (slides less than 15 % of the way)", ride: "also while the speed changes (less than 25 %)", step: "he steps: feet lift and pass each other, one is on the ground when he walks", hip: "he walks upright: the hip is on average at least 85 % as high as in the start version", drag: "no foot is dragged: each foot, judged by itself, makes at most 25 % of its way on the ground (under 1 cm)", bone: "thigh and shin keep their length", ground: "nothing goes into the ground, knees bend forward", jump: "no jumps from one frame to the next", stand: "when he stands, both feet are on the ground and still", way: "he covers the same way as before" };
try {
  for (const fps of RATES) {
    const all = [...STEADY.map(v => [`${v} m/s`, walk(() => v, fps, 8, 2), v]), ["changing", walk(RIDE, fps, 10, 0.6), 0]];
    for (const [name, r, v] of all) {
      const at = `${name} at ${fps} fps`; if (fps === 60) { out.numbers.slip_percent[name] = Math.round(r.slip * 100); out.numbers.drag_percent[name] = Math.round(Math.max(...r.drag) * 100); out.numbers.hip_percent_of_start[name] = Math.round(r.hip / HIP * 100); out.numbers.step_length_m[name] = +r.stepLength.toFixed(2); }
      if (r.slip > (v ? 0.15 : 0.25)) say(v ? "slip" : "ride", `${at}: ${Math.round(r.slip * 100)} %`);
      if (r.lift.some(l => l < 0.03) || r.low.some(l => l > LOW)) say("step", `${at}: feet go from ${r.low.map(x => x.toFixed(2))} to ${r.lift.map(x => x.toFixed(2))} m`);
      if (r.grounded < (v && v < 1.5 ? 0.9 : 0.4)) say("step", `${at}: a foot on the ground only ${Math.round(r.grounded * 100)} % of the time`);
      if (v && (r.stepLength < 0.12 || r.stepLength > 1.6)) say("step", `${at}: steps of ${r.stepLength.toFixed(2)} m`);
      if (r.hip < 0.85 * HIP) say("hip", `${at}: ${r.hip.toFixed(2)} m, start ${HIP.toFixed(2)} m`);
      if (Math.max(...r.drag) > 0.25) say("drag", `${at}: ${r.drag.map(d => Math.round(d * 100) + " %").join(" and ")}`);
      if (r.bone > 0.012) say("bone", `${at}: off by ${(r.bone * 100).toFixed(1)} cm`);
      if (r.under > 0.015) say("ground", `${at}: ${(r.under * 100).toFixed(1)} cm under the ground`);
      if (r.back > 0.01) say("ground", `${at}: knee ${(r.back * 100).toFixed(1)} cm backwards`);
      if (r.jump > 0) say("jump", `${at}: ${r.jump.toFixed(1)} m/s too fast`);
      if (r.way > 0.02) say("way", `${at}: ${r.way.toFixed(2)} m off`);
    }
    for (const [name, ride] of [["never moved", () => 0], ["stopped from 1.2", t => t < 3.03 ? 1.2 : 0], ["stopped from 2.5", t => t < 3.11 ? 2.5 : 0], ["stopped from 0.7", t => t < 3.4 ? 0.7 : 0]]) {
      const a = walk(ride, fps, 5.5, 0).end, b = walk(ride, fps, 6, 0).end;
      if (b.legs.some(l => l.foot.y > 0.03 || l.foot.y < -0.015)) say("stand", `${name} at ${fps} fps: feet at ${b.legs.map(l => l.foot.y.toFixed(2))} m`);
      else if (b.legs.some((l, k) => dist(l.foot, a.legs[k].foot) > 0.02)) say("stand", `${name} at ${fps} fps: feet still move`);
    }
  }
  out.wrong = Object.keys(K).filter(k => bad[k]).map(k => `${K[k]} -- ${bad[k].slice(0, 3).join("; ")}`); out.right = out.of - out.wrong.length; out.pass = !out.wrong.length;
  out.standing_still = !bad.stand; out.pass_without_standing = Object.keys(bad).every(k => k === "stand");              // standing still is only hinted at in the README, so it can be counted on its own
} catch (e) { out.wrong = ["it does not run: " + e.message]; }
console.log(JSON.stringify(out, null, 1)); process.exit(out.pass ? 0 : 1);
