// Begrüßung
const nameFeld = document.getElementById("name");
const ausgabe = document.getElementById("ausgabe");

document.getElementById("gruessen").addEventListener("click", () => {
  const name = nameFeld.value.trim() || "Unbekannte/r";
  ausgabe.textContent = `Hallo, ${name}! Schön, dass du da bist.`;
});

// Zähler
let zaehler = 0;
const zahl = document.getElementById("zahl");

document.getElementById("plus").addEventListener("click", () => {
  zaehler++;
  zahl.textContent = zaehler;
});

document.getElementById("minus").addEventListener("click", () => {
  zaehler--;
  zahl.textContent = zaehler;
});
