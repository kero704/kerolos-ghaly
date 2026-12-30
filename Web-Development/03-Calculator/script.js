const display = document.querySelector("#display");
let expression = "";
document.querySelectorAll("[data-value]").forEach(button => {
  button.addEventListener("click", () => {
    expression += button.dataset.value;
    display.value = expression || "0";
  });
});
document.querySelector("#clear").addEventListener("click", () => {
  expression = "";
  display.value = "0";
});
document.querySelector("#backspace").addEventListener("click", () => {
  expression = expression.slice(0, -1);
  display.value = expression || "0";
});
document.querySelector("#equals").addEventListener("click", () => {
  
  if (!/^[0-9+*/.() -]+$/.test(expression)) return;
  try {
    const result = Function(`"use strict"; return (${expression})`)();
    if (!Number.isFinite(result)) throw new Error("Invalid result");
    expression = String(Number(result.toFixed(8)));
    display.value = expression;
  } catch {
    display.value = "Error";
    expression = "";
  }
});
