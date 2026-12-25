let authMode = "login";
let selectedCategory = "";
let savedAnswers = {};

const $ = id => document.getElementById(id);

async function api(url, method = "GET", data = null) {
    const options = {
        method,
        headers: {"Content-Type": "application/json"}
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(url, options);
    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || "Something went wrong");
    }

    return result;
}

function showMessage(id, message) {
    $(id).textContent = message;
}

function showAuth(mode) {
    authMode = mode;

    $("loginTab").classList.toggle("active", mode === "login");
    $("registerTab").classList.toggle("active", mode === "register");
    $("nameInput").classList.toggle("hidden", mode !== "register");
    $("authSubmit").textContent = mode === "login" ? "Login" : "Create Account";
    showMessage("authMessage", "");
}

$("authForm").addEventListener("submit", async event => {
    event.preventDefault();

    const data = {
        name: $("nameInput").value.trim(),
        email: $("emailInput").value.trim(),
        password: $("passwordInput").value
    };

    try {
        const result = await api(
            `/api/${authMode}`,
            "POST",
            data
        );

        showMessage("authMessage", result.message);
        await openDashboard();

    } catch (error) {
        showMessage("authMessage", error.message);
    }
});

async function openDashboard() {
    const result = await api("/api/me");

    if (!result.logged_in) return;

    $("authSection").classList.add("hidden");
    $("dashboard").classList.remove("hidden");
    $("logoutBtn").classList.remove("hidden");
    $("userName").textContent = result.name;
    $("welcome").textContent = result.name;

    if (result.profile) {
        selectedCategory = result.profile.category;
        savedAnswers = result.profile.answers;
        $("generateBtn").classList.remove("hidden");

        if (selectedCategory === "patient") {
            $("doctorSection").classList.remove("hidden");
        }
    }

    await loadPlans();
    await loadTasks();
    await loadChatHistory();
}

async function logout() {
    await api("/api/logout", "POST");
    location.reload();
}

async function selectCategory(category) {
    selectedCategory = category;
    $("profileSection").classList.remove("hidden");
    $("doctorSection").classList.toggle("hidden", category !== "patient");

    $("profileTitle").textContent =
        category.replace("_", " ").toUpperCase() + " DETAILS";

    $("questionFields").innerHTML = "Loading questions...";

    try {
        const result = await api(`/api/questions/${category}`);
        const fields = $("questionFields");

        fields.innerHTML = "";

        result.questions.forEach(question => {
            const wrapper = document.createElement("div");
            wrapper.className = "question-item";

            const label = document.createElement("label");
            label.textContent = question.label;

            const input = document.createElement("input");
            input.name = question.key;
            input.required = true;
            input.value = savedAnswers[question.key] || "";
            input.placeholder = "Enter your answer";

            wrapper.append(label, input);
            fields.appendChild(wrapper);
        });

        $("profileSection").scrollIntoView({behavior: "smooth"});

    } catch (error) {
        showMessage("profileMessage", error.message);
    }
}

$("profileForm").addEventListener("submit", async event => {
    event.preventDefault();

    const answers = {};

    $("questionFields").querySelectorAll("input").forEach(input => {
        answers[input.name] = input.value.trim();
    });

    try {
        await api("/api/profile", "POST", {
            category: selectedCategory,
            answers
        });

        savedAnswers = answers;
        $("generateBtn").classList.remove("hidden");

        showMessage("profileMessage", "Your details have been saved!");

    } catch (error) {
        showMessage("profileMessage", error.message);
    }
});

async function generatePlan() {
    $("generateBtn").textContent = "Creating your plan...";

    try {
        const result = await api("/api/generate-plan", "POST");

        $("generateBtn").textContent = "Generate My Personalized Plan";

        alert("Your personalized plan has been created!");
        await loadPlans();
        await loadTasks();

        $("planSection").scrollIntoView({behavior: "smooth"});

    } catch (error) {
        $("generateBtn").textContent = "Generate My Personalized Plan";
        alert(error.message);
    }
}

async function loadPlans() {
    try {
        const result = await api("/api/plans");
        const container = $("plansList");

        container.innerHTML = "";

        if (!result.plans.length) {
            container.textContent = "No saved plans yet.";
            return;
        }

        result.plans.forEach(plan => {
            const card = document.createElement("div");
            card.className = "plan-card";

            const heading = document.createElement("h3");
            heading.textContent = plan.title;

            const content = document.createElement("p");
            content.textContent = JSON.stringify(plan.content, null, 2);

            const date = document.createElement("small");
            date.textContent = "Created: " + plan.created_at;

            card.append(heading, content, date);
            container.appendChild(card);
        });

    } catch (error) {
        $("plansList").textContent = error.message;
    }
}

async function loadTasks() {
    try {
        const result = await api("/api/tasks");
        const container = $("tasksList");

        container.innerHTML = "";

        if (!result.tasks.length) {
            container.textContent = "No tasks yet.";
            return;
        }

        result.tasks.forEach(task => {
            const row = document.createElement("label");
            row.className = "task-row" + (task.completed ? " done" : "");

            const checkbox = document.createElement("input");
            checkbox.type = "checkbox";
            checkbox.checked = Boolean(task.completed);

            checkbox.addEventListener("change", async () => {
                try {
                    await api(`/api/tasks/${task.id}`, "POST", {
                        completed: checkbox.checked
                    });
                    await loadTasks();
                } catch (error) {
                    alert(error.message);
                }
            });

            const text = document.createElement("span");
            text.textContent = `${task.time || ""} - ${task.task}`;

            row.append(checkbox, text);
            container.appendChild(row);
        });

    } catch (error) {
        $("tasksList").textContent = error.message;
    }
}

$("doctorForm").addEventListener("submit", async event => {
    event.preventDefault();

    $("doctorResults").textContent = "Searching healthcare listings...";

    try {
        const result = await api("/api/doctors", "POST", {
            specialty: $("doctorSpecialty").value.trim(),
            location: $("doctorLocation").value.trim()
        });

        const container = $("doctorResults");
        container.innerHTML = "";

        if (result.error) {
            container.textContent = result.error;
            return;
        }

        const heading = document.createElement("p");
        heading.textContent = `Search area: ${result.location || ""}`;
        container.appendChild(heading);

        if (!result.results.length) {
            const empty = document.createElement("p");
            empty.textContent = "No matching mapped listings found. Try a broader specialty or nearby location.";
            container.appendChild(empty);
        }

        result.results.forEach(item => {
            const card = document.createElement("div");
            card.className = "doctor-card";

            const name = document.createElement("h3");
            name.textContent = item.name;

            const details = document.createElement("p");
            details.textContent =
                `Type: ${item.type}\nSpecialty: ${item.specialty}\nAddress: ${item.address}\nPhone: ${item.phone}`;

            card.append(name, details);

            if (item.website) {
                const website = document.createElement("a");
                website.href = item.website;
                website.target = "_blank";
                website.rel = "noopener noreferrer";
                website.textContent = "Website";
                card.appendChild(website);
            }

            const map = document.createElement("a");
            map.href = item.map;
            map.target = "_blank";
            map.rel = "noopener noreferrer";
            map.textContent = "View map listing";
            card.appendChild(map);

            container.appendChild(card);
        });

        const note = document.createElement("p");
        note.className = "muted tiny";
        note.textContent = result.notice || "";
        container.appendChild(note);

    } catch (error) {
        $("doctorResults").textContent = error.message;
    }
});

function addBubble(message, role) {
    const bubble = document.createElement("div");
    bubble.className = `bubble ${role}`;
    bubble.textContent = message;

    $("chatMessages").appendChild(bubble);
    $("chatMessages").scrollTop = $("chatMessages").scrollHeight;

    return bubble;
}

$("chatForm").addEventListener("submit", async event => {
    event.preventDefault();

    const message = $("chatInput").value.trim();

    if (!message) return;

    addBubble(message, "user");
    $("chatInput").value = "";

    const loading = addBubble("Thinking...", "assistant");

    try {
        const result = await api("/api/chat", "POST", {message});
        loading.textContent = result.reply;

    } catch (error) {
        loading.textContent = error.message;
    }
});

async function loadChatHistory() {
    try {
        const result = await api("/api/chat-history");
        const container = $("chatMessages");
        container.innerHTML = "";

        if (!result.history.length) {
            addBubble("Hello! What would you like help with today?", "assistant");
            return;
        }

        result.history.forEach(item => {
            addBubble(item.message, item.role);
        });

    } catch (error) {
        console.error(error);
    }
}

async function startApp() {
    try {
        await openDashboard();
    } catch (error) {
        console.error(error);
    }
}

startApp();