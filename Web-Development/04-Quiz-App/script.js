const questions = [
  { q: "Which language adds interactivity to web pages?", a: ["HTML", "CSS", "JavaScript", "SQL"], correct: 2 },
  { q: "Which tag creates a hyperlink?", a: ["<link>", "<a>", "<href>", "<url>"], correct: 1 },
  { q: "Which CSS property changes text color?", a: ["font-style", "background", "text-size", "color"], correct: 3 }
];
let index = 0, score = 0, answered = false;
const question = document.querySelector("#question");
const answers = document.querySelector("#answers");
const feedback = document.querySelector("#feedback");
const next = document.querySelector("#next");
function render() {
  answered = false;
  feedback.textContent = "";
  next.disabled = true;
  document.querySelector("#progress").textContent = `Question ${index + 1} of ${questions.length}`;
  question.textContent = questions[index].q;
  answers.innerHTML = "";
  questions[index].a.forEach((answer, i) => {
    const button = document.createElement("button");
    button.textContent = answer;
    button.addEventListener("click", () => choose(i, button));
    answers.append(button);
  });
}
function choose(choice, selected) {
  if (answered) return;
  answered = true;
  const correct = choice === questions[index].correct;
  if (correct) score++;
  feedback.textContent = correct ? "Correct!" : `Not quite. Correct answer: ${questions[index].a[questions[index].correct]}`;
  [...answers.children].forEach((button, i) => {
    button.disabled = true;
    if (i === questions[index].correct) button.style.borderColor = "green";
  });
  next.disabled = false;
}
next.addEventListener("click", () => {
  index++;
  if (index < questions.length) render();
  else {
    question.textContent = `Quiz complete! Your score: ${score}/${questions.length}`;
    answers.innerHTML = "";
    feedback.textContent = "Refresh the page to try again.";
    next.hidden = true;
    document.querySelector("#progress").textContent = "Results";
  }
});
render();
