
const taskInput = document.getElementById("taskInput");
const taskList = document.getElementById("taskList");

// Load saved tasks when the page opens
async function loadTasks() {
    const response = await fetch("/api/tasks");
    const tasks = await response.json();

    taskList.innerHTML = "";

    tasks.forEach(task => {
        displayTask(task);
    });
}

// Display a task
function displayTask(task) {
    const li = document.createElement("li");

    const taskText = document.createElement("span");
    taskText.textContent = task.title;

    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Delete";

    deleteButton.onclick = () => deleteTask(task.id, li);

    li.appendChild(taskText);
    li.appendChild(deleteButton);

    taskList.appendChild(li);
}

// Add and save a task
async function addTask() {
    const title = taskInput.value.trim();

    if (!title) {
        alert("Please enter a task!");
        return;
    }

    const response = await fetch("/api/tasks", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ title: title })
    });

    if (response.ok) {
        const task = await response.json();
        displayTask(task);
        taskInput.value = "";
    } else {
        alert("Could not save your task.");
    }
}

// Delete a task from the database
async function deleteTask(id, element) {
    const response = await fetch(`/api/tasks/${id}`, {
        method: "DELETE"
    });

    if (response.ok) {
        element.remove();
    } else {
        alert("Could not delete task.");
    }
}

// Load tasks automatically
loadTasks();
