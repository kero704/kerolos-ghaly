const form = document.querySelector("#entry-form");
const description = document.querySelector("#description");
const amount = document.querySelector("#amount");
const list = document.querySelector("#entries");
let entries = JSON.parse(localStorage.getItem("expenseEntries") || "[]");
const money = value => value.toFixed(2);
function render() {
  const income = entries.filter(e => e.amount > 0).reduce((sum,e) => sum + e.amount,0);
  const expenses = entries.filter(e => e.amount < 0).reduce((sum,e) => sum + Math.abs(e.amount),0);
  document.querySelector("#income").textContent = money(income);
  document.querySelector("#expenses").textContent = money(expenses);
  document.querySelector("#balance").textContent = money(income-expenses);
  list.innerHTML = "";
  entries.forEach(entry => {
    const li = document.createElement("li");
    const label = document.createElement("span");
    label.textContent = entry.description;
    const value = document.createElement("strong");
    value.textContent = `${entry.amount >= 0 ? "+" : "-"}${money(Math.abs(entry.amount))}`;
    li.append(label,value); list.append(li);
  });
}
form.addEventListener("submit", event => {
  event.preventDefault();
  const value = Number(amount.value);
  if (!Number.isFinite(value) || value === 0) return;
  entries.push({description: description.value.trim(), amount: value});
  localStorage.setItem("expenseEntries", JSON.stringify(entries));
  form.reset(); render();
});
render();
