const API_URL = "Type_Your_API_Here";

// 1. READ
async function loadTasks() {
  const res = await fetch(API_URL);
  const data = await res.json();
  const tasks = Array.isArray(data) ? data : Object.values(data).find(Array.isArray) || [];

  const list = document.getElementById("taskList");
  list.innerHTML = "";

  tasks.forEach(task => {
    const li = document.createElement("li");
    li.innerHTML = `
      <span class="${task.done ? 'done' : ''}">${task.title}</span>
      <div class="actions">
        <button onclick="toggleTask(${task.id}, '${task.title}', ${!task.done})">
          ${task.done ? 'Undo' : 'Done'}
        </button>
        <button style="background:#ffc107; color:black;" onclick="editTask(${task.id}, '${task.title}', ${task.done})">
          Edit
        </button>
        <button class="delete-btn" onclick="deleteTask(${task.id})">Delete</button>
      </div>
    `;
    list.appendChild(li);
  });
}

// 2. CREATE
async function addTask() {
  const input = document.getElementById("taskInput");
  if (!input.value.trim()) return;

  await fetch(API_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: input.value })
  });

  input.value = "";
  loadTasks();
}

// 3A. UPDATE (Toggle Done)
async function toggleTask(id, title, done) {
  await fetch(`${API_URL}/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, done })
  });
  loadTasks();
}

// 3B. UPDATE (Edit Title)
async function editTask(id, oldTitle, done) {
  const newTitle = prompt("Edit task:", oldTitle);
  if (!newTitle || !newTitle.trim()) return;

  await fetch(`${API_URL}/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: newTitle.trim(), done })
  });
  loadTasks();
}

// 4. DELETE
async function deleteTask(id) {
  await fetch(`${API_URL}/${id}`, { method: "DELETE" });
  loadTasks();
}

loadTasks();
