const tabs = document.querySelector(".tabbar");
const buttons = [...tabs.querySelectorAll("button")];
const next = document.querySelector(".next");
let current = 0;

function showForm(index) {
  current = index;
  buttons.forEach((button, i) => {
    button.setAttribute("aria-pressed", String(i === index));
    document.getElementById(button.getAttribute("aria-controls")).hidden = i !== index;
  });
  next.textContent = index === buttons.length - 1 ? "Start again ↺" : "Next form →";
}

buttons.forEach((button, index) => button.addEventListener("click", () => showForm(index)));
next.addEventListener("click", () => showForm((current + 1) % buttons.length));
showForm(0);
tabs.hidden = next.hidden = false;

const copy = document.querySelector(".copy");
if (navigator.clipboard) {
  copy.hidden = false;
  copy.addEventListener("click", async () => {
    const prompt = document.getElementById(copy.dataset.copy);
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      copy.textContent = "Prompt copied ✓";
    } catch {
      window.getSelection().selectAllChildren(prompt);
      copy.textContent = "Select and copy the text above";
    }
    setTimeout(() => { copy.textContent = "Copy prompt"; }, 3000);
  });
}
