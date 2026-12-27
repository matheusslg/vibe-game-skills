const TEXT = {
  en: { title: "Paused", resume: "Back to game", save: "Save game", options: "Options", quit: "Quit game" },
  de: { title: "Pause", resume: "Zurück zum Spiel", save: "Spiel speichern", options: "Einstellungen", quit: "Spiel beenden" },
  fi: { title: "Tauko", resume: "Jatka peliä", save: "Tallenna peli", options: "Asetukset", quit: "Lopeta peli" },
};
const text = (id, lang) => TEXT[lang][id] ?? "?" + id;
const textWidth = (words, size) => Math.ceil(words.length * size * 0.56);   // our font: every letter is equally wide
module.exports = { TEXT, text, textWidth };
