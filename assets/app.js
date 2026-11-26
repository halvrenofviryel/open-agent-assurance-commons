"use strict";

const grid = document.querySelector("#component-grid");
const buttons = [...document.querySelectorAll("[data-filter]")];

function escapeHtml(value) {
  return String(value).replace(/[&<>'"]/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;"
  }[character]));
}

function render(components, filter) {
  const visible = filter === "ALL" ? components : components.filter(item => item.maturity === filter);
  grid.innerHTML = visible.map(item => `
    <article class="component" data-maturity="${escapeHtml(item.maturity)}">
      <span class="status">${escapeHtml(item.maturity)}</span>
      <h3><a href="${escapeHtml(item.url)}">${escapeHtml(item.name)}</a></h3>
      <p>${escapeHtml(item.role)}</p>
      <p class="meta"><strong>License:</strong> ${escapeHtml(item.license)}<br><strong>Source use:</strong> ${escapeHtml(item.incorporation)}</p>
      <p class="limit"><strong>Boundary:</strong> ${escapeHtml(item.limits)}</p>
    </article>`).join("");
}

fetch("component-registry.json")
  .then(response => {
    if (!response.ok) throw new Error(`registry request failed: ${response.status}`);
    return response.json();
  })
  .then(data => {
    render(data.components, "ALL");
    buttons.forEach(button => button.addEventListener("click", () => {
      buttons.forEach(candidate => candidate.classList.toggle("active", candidate === button));
      render(data.components, button.dataset.filter);
    }));
  })
  .catch(error => {
    grid.innerHTML = `<p>Component registry unavailable. Open <a href="component-registry.json">component-registry.json</a> directly. ${escapeHtml(error.message)}</p>`;
  });
