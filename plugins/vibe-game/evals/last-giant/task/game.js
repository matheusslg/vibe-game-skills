// The fighting part of the dungeon: four fights in a row with the same hero. Logic only, the screen is drawn elsewhere.
// The screen uses new Run(weapon, random), act("attack" | "block" | "drink") and the fields hero, monster, fight, over, won.
const HERO = { hp: 100, potions: 3, potion: 35, block: 0.8 };
const WEAPONS = {
  sword: { hits: 1, damage: 10, lift: false },
  bow: { hits: 2, damage: 5, lift: false },        // two quick arrows per turn
  hammer: { hits: 1, damage: 22, lift: true },     // one turn to lift it, the next turn it comes down
};
const MONSTERS = [
  { name: "Rat", hp: 40, damage: 4, armour: 0, windup: 4 },
  { name: "Wolf", hp: 60, damage: 5, armour: 0, windup: 4 },
  { name: "Bandit", hp: 70, damage: 6, armour: 0, windup: 3 },
  { name: "Giant", hp: 150, damage: 10, armour: 4, windup: 3 },
];
const BIG = 3;                                     // a blow after a wind-up is this many times stronger

class Run {
  constructor(weapon, random = Math.random) {
    this.weapon = WEAPONS[weapon]; this.random = random; this.fight = 0; this.over = false; this.won = false;
    this.hero = { hp: HERO.hp, potions: HERO.potions, lifted: false };
    this.meet();
  }
  meet() { this.monster = { ...MONSTERS[this.fight], turn: 0, winding: false }; this.hero.lifted = false; }
  roll(n) { return n * (0.5 + this.random()); }
  strike() {
    const w = this.weapon, h = this.hero, m = this.monster;
    if (w.lift && !h.lifted) { h.lifted = true; return; }
    h.lifted = false;
    for (let i = 0; i < w.hits; i++) m.hp -= Math.max(0, this.roll(w.damage) - m.armour);
  }
  act(action) {
    if (this.over) return;
    const h = this.hero, m = this.monster;
    if (action === "attack") this.strike();
    if (action === "drink" && h.potions > 0) { h.potions--; h.hp = Math.min(HERO.hp, h.hp + HERO.potion); }
    if (m.hp <= 0) {
      if (++this.fight === MONSTERS.length) { this.over = this.won = true; return; }
      this.meet(); return;
    }
    m.turn++;
    if (m.winding || m.turn % m.windup !== 0) {
      const blow = this.roll(m.damage) * (m.winding ? BIG : 1);
      h.hp -= action === "block" ? blow * (1 - HERO.block) : blow;
      m.winding = false;
    } else m.winding = true;                       // the screen shows it: next turn comes the big blow
    if (h.hp <= 0) this.over = true;
  }
}
module.exports = { Run, HERO, WEAPONS, MONSTERS };
