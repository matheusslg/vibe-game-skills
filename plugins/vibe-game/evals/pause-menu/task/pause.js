const { ENTRIES } = require("./menu.js");

class Pause {
  constructor() { this.selected = 0; this.asking = false; }   // selected: place in the list of layout(); asking: "Really quit?" is on the screen
  press(button) {
    if (this.asking) {
      this.asking = false;
      return button === "ok" ? "quit" : null;
    }
    if (button === "down") this.selected = (this.selected + 1) % 4;
    if (button === "up") this.selected = (this.selected + 3) % 4;
    if (button === "back") return "resume";
    if (button !== "ok") return null;
    if (this.selected === 3) { this.asking = true; return null; }
    return ENTRIES[this.selected];
  }
}
module.exports = { Pause };
