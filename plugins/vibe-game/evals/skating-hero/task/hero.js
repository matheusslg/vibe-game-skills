const THIGH = 0.45, SHIN = 0.45, HIP = 0.88, PUSH = 5;      // PUSH: how fast he changes speed, m/s per second

class Hero {
  constructor() { this.x = 0; this.speed = 0; this.time = 0; }
  update(dt, wanted) {
    this.speed += Math.max(-PUSH * dt, Math.min(PUSH * dt, wanted - this.speed));
    this.x += this.speed * dt;
    this.time += dt;
  }
  leg(hip, swing) {
    const a = 0.45 * Math.sin(swing), b = a - 0.35 * (1 + Math.cos(swing));      // angles of thigh and shin, 0 = straight down
    const knee = { x: hip.x + THIGH * Math.sin(a), y: hip.y - THIGH * Math.cos(a) };
    return { knee, foot: { x: knee.x + SHIN * Math.sin(b), y: knee.y - SHIN * Math.cos(b) } };
  }
  pose() {
    const hip = { x: this.x, y: HIP }, swing = this.speed > 0 ? this.time * 6 : 0;
    return { hip, legs: [this.leg(hip, swing), this.leg(hip, swing + Math.PI)] };
  }
}
module.exports = { Hero, THIGH, SHIN };
