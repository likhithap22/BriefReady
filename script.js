
async function generateBrief() {
    const input = document.getElementById("projectRequest").value;
    const message = document.getElementById("message");
    const button = document.getElementById("generateBtn");

    if (!input.trim()) {
        message.textContent = "Please enter your project request.";
        return;
    }

    button.disabled = true;
    button.textContent = "Generating...";
    message.textContent = "";

    try {
        const response = await fetch("/api/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ request: input })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        document.getElementById("original").textContent = data.original;

        document.getElementById("confirmed").textContent =
            data.confirmed.map(item => "• " + item).join("\n");

        document.getElementById("unclear").textContent =
            data.unclear.map(item => "• " + item).join("\n");

        document.getElementById("missing").textContent =
            data.missing.map(item => "• " + item).join("\n");

        // Create actual clickable checkboxes
        const deliverables = document.getElementById("deliverables");

        deliverables.replaceChildren();

        data.deliverables.forEach((item, index) => {
            const label = document.createElement("label");
            label.className = "task";

            const checkbox = document.createElement("input");
            checkbox.type = "checkbox";
            checkbox.id = "task" + index;

            const span = document.createElement("span");
            span.textContent = item;

            label.appendChild(checkbox);
            label.appendChild(span);

            deliverables.appendChild(label);
        });

        document.getElementById("questions").textContent =
            data.questions.map(item => "• " + item).join("\n");

        document.getElementById("resultSection").hidden = false;

        message.textContent = "Your project brief is ready!";

    } catch (error) {
        message.textContent = error.message;
    } finally {
        button.disabled = false;
        button.textContent = "Generate Project Brief";
    }
}


// Copy the complete project brief
async function copyBrief() {
    const sections = [
        ["Original Request", "original"],
        ["Confirmed Requirements", "confirmed"],
        ["Unclear Requirements", "unclear"],
        ["Missing Decisions", "missing"],
        ["Questions to Ask the Client", "questions"]
    ];

    let brief = sections.map(([title, id]) => {
        return title + "\n" +
            document.getElementById(id).innerText;
    }).join("\n\n");

    const tasks = document.querySelectorAll("#deliverables .task");

    brief += "\n\nDeliverables Checklist\n";

    tasks.forEach(task => {
        const checkbox = task.querySelector("input");
        const text = task.querySelector("span").textContent;

        brief += (checkbox.checked ? "☑ " : "☐ ") + text + "\n";
    });

    try {
        await navigator.clipboard.writeText(brief);
        alert("Project brief copied successfully!");
    } catch (error) {
        alert("Copy failed. Please copy the brief manually.");
    }
}
