const filters = document.querySelectorAll(".filter");
const searchInput = document.getElementById("searchInput");
const noResults = document.getElementById("noResults");
let currentFilter = "all";

function applyFilters() {
    const items = document.querySelectorAll(".task-item");
    const query = searchInput.value.toLowerCase().trim();
    let visible = 0;
    items.forEach(item => {
        const statusMatch = currentFilter === "all" || item.dataset.status === currentFilter;
        const searchMatch = item.dataset.title.includes(query);
        const show = statusMatch && searchMatch;
        item.style.display = show ? "flex" : "none";
        if (show) visible++;
    });
    noResults.style.display = items.length > 0 && visible === 0 ? "block" : "none";
}

filters.forEach(button => {
    button.addEventListener("click", () => {
        filters.forEach(b => b.classList.remove("active"));
        button.classList.add("active");
        currentFilter = button.dataset.filter;
        applyFilters();
    });
});

searchInput.addEventListener("input", applyFilters);

async function toggleTask(id) {
    await fetch(`/toggle/${id}`, {method: "POST"});
    showToast("Task status updated");
    setTimeout(() => location.reload(), 350);
}

async function deleteTask(id) {
    if (!confirm("Delete this task?")) return;
    await fetch(`/delete/${id}`, {method: "POST"});
    showToast("Task deleted");
    setTimeout(() => location.reload(), 350);
}

function showToast(message) {
    const toast = document.getElementById("toast");
    toast.textContent = message;
    toast.classList.add("show");
    setTimeout(() => toast.classList.remove("show"), 1800);
}

const themeToggle = document.getElementById("themeToggle");
if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark");
    themeToggle.textContent = "☀";
}
themeToggle.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    const dark = document.body.classList.contains("dark");
    localStorage.setItem("theme", dark ? "dark" : "light");
    themeToggle.textContent = dark ? "☀" : "☾";
});
