const form = document.querySelector("#task-form");
const input = document.querySelector("#task-input");
const list = document.querySelector("#task-list");
const clearButton = document.querySelector("#clear-completed");
let tasks = JSON.parse(localStorage.getItem("tasks") || "[]");

function save() {
  localStorage.setItem("tasks", JSON.stringify(tasks));
  render();
}
function render() {
  list.innerHTML = "";
  tasks.forEach(task => {
    const item = document.createElement("li");
    if (task.done) item.classList.add("done");
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.checked = task.done;
    checkbox.addEventListener("change", () => {
      task.done = checkbox.checked;
      save();
    });
    const label = document.createElement("span");
    label.textContent = task.text;
    const remove = document.createElement("button");
    remove.textContent = "Delete";
    remove.className = "delete";
    remove.addEventListener("click", () => {
      tasks = tasks.filter(t => t.id !== task.id);
      save();
    });
    item.append(checkbox, label, remove);
    list.append(item);
  });
}
form.addEventListener("submit", event => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  tasks.push({ id: Date.now(), text, done: false });
  input.value = "";
  save();
});
clearButton.addEventListener("click", () => {
  tasks = tasks.filter(task => !task.done);
  save();
});
render();
