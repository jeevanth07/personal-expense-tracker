document.addEventListener("DOMContentLoaded", function () {
  const dateInput = document.getElementById("transactionDate");
  if (dateInput && !dateInput.value) dateInput.value = new Date().toISOString().slice(0, 10);
  const searchInput = document.getElementById("transactionSearch");
  const table = document.getElementById("transactionsTable");
  if (searchInput && table) {
    searchInput.addEventListener("input", function () {
      const query = searchInput.value.toLowerCase();
      table.querySelectorAll("tbody tr").forEach(row => {
        row.style.display = row.innerText.toLowerCase().includes(query) ? "" : "none";
      });
    });
  }
});
