const byId = id => document.getElementById(id);
const count = byId("count");
const fields = document.querySelectorAll("#items li div");
let theory = [], practice = [], tickets = [], index = 0;

function pick(options) {
  return options[Math.floor(Math.random() * options.length)];
}

function newTicket() {
  const first = pick(theory);
  return [first, pick(theory.filter(text => text !== first)), pick(practice)];
}

function show() {
  byId("number").textContent = "Билет № " + String(index + 1).padStart(2, "0");
  byId("position").textContent = (index + 1) + " из " + tickets.length;
  fields.forEach((line, i) => line.textContent = tickets[index][i]);
  byId("prev").disabled = byId("next").disabled = tickets.length === 1;
  byId("less").disabled = tickets.length === 1;
  byId("more").disabled = tickets.length === 100;
}

function setCount(value) {
  const n = Math.min(100, Math.max(1, Math.round(value || 1)));
  count.value = n;
  while (tickets.length < n) tickets.push(newTicket());
  tickets.length = n;
  index = Math.min(index, n - 1);
  show();
}

byId("more").onclick = () => setCount(tickets.length + 1);
byId("less").onclick = () => setCount(tickets.length - 1);
count.onchange = () => setCount(count.valueAsNumber);
count.onkeydown = event => { if (event.key === "Enter") count.blur(); };
byId("prev").onclick = () => {
  index = (index + tickets.length - 1) % tickets.length;
  show();
};
byId("next").onclick = () => {
  index = (index + 1) % tickets.length;
  show();
};
byId("mix").onclick = () => {
  tickets = tickets.map(newTicket);
  index = 0;
  show();
};

byId("download").onclick = async () => {
  byId("error").textContent = "";
  byId("download").disabled = true;
  try {
    await downloadWord(tickets.slice());
  } catch {
    byId("error").textContent = "Не удалось создать документ. Проверьте подключение и попробуйте ещё раз.";
  } finally {
    byId("download").disabled = false;
  }
};

async function start() {
  const response = await fetch("questions.json");
  if (!response.ok) throw new Error("Банк вопросов недоступен");
  const questions = await response.json();
  const group = type => [...new Set(questions.filter(q => q.type === type).map(q => q.text))];
  theory = group("теория");
  practice = group("практика");
  if (theory.length < 2 || practice.length === 0) throw new Error("Недостаточно вопросов");
  count.disabled = byId("mix").disabled = byId("download").disabled = false;
  setCount(5);
}

start().catch(() => {
  byId("error").textContent = "Не удалось загрузить вопросы. Обновите страницу или скачайте пример ниже.";
});
