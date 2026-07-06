const quotes = window.QUOTES_DATA || [];
const tbody = document.querySelector("#quoteBody");
const searchInput = document.querySelector("#searchInput");
const emptyState = document.querySelector("#emptyState");
const sortButtons = document.querySelectorAll("th button");

let sortKey = "저자";
let sortDirection = "asc";

function normalize(value) {
  return String(value || "").toLocaleLowerCase("ko-KR");
}

function escapeHtml(value) {
  const div = document.createElement("div");
  div.textContent = value;
  return div.innerHTML;
}

function getVisibleRows() {
  const keyword = normalize(searchInput.value.trim());
  const filtered = quotes.filter((row) => {
    return Object.values(row).some((value) => normalize(value).includes(keyword));
  });

  filtered.sort((a, b) => {
    const left = normalize(a[sortKey]);
    const right = normalize(b[sortKey]);
    return left.localeCompare(right, "ko-KR") * (sortDirection === "asc" ? 1 : -1);
  });

  return filtered;
}

function render() {
  const rows = getVisibleRows();
  tbody.innerHTML = rows.map((row) => `
    <tr>
      <td class="quote">${escapeHtml(row["명언"])}</td>
      <td class="author">${escapeHtml(row["저자"])}</td>
      <td class="date">${escapeHtml(row["생년월일"])}</td>
      <td class="location">${escapeHtml(row["출생지"])}</td>
      <td class="tags">${escapeHtml(row["태그"])}</td>
    </tr>
  `).join("");

  emptyState.hidden = rows.length > 0;

  sortButtons.forEach((button) => {
    button.classList.toggle("asc", button.dataset.key === sortKey && sortDirection === "asc");
    button.classList.toggle("desc", button.dataset.key === sortKey && sortDirection === "desc");
  });
}

searchInput.addEventListener("input", render);

sortButtons.forEach((button) => {
  button.addEventListener("click", () => {
    if (sortKey === button.dataset.key) {
      sortDirection = sortDirection === "asc" ? "desc" : "asc";
    } else {
      sortKey = button.dataset.key;
      sortDirection = "asc";
    }
    render();
  });
});

render();
