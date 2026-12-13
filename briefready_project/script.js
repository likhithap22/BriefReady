
// ------------------------------------
// GENERATE PROJECT BRIEF
// ------------------------------------

async function generateBrief() {

    const input = document.getElementById("projectRequest").value;
    const message = document.getElementById("message");
    const button = document.getElementById("generateBtn");

    if (!input.trim()) {
        message.textContent = "Please enter your project request.";
        return;
    }

    if (input.trim().length < 20) {
        message.textContent = "Please enter at least 20 characters.";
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
            body: JSON.stringify({
                request: input
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        // ORIGINAL REQUEST
        document.getElementById("original").textContent =
            data.original;

        // PROJECT TYPE
        const projectType = document.getElementById("projectType");

        if (projectType) {
            projectType.textContent = data.project_type || "General Project";
        }

        // CONFIRMED REQUIREMENTS
        document.getElementById("confirmed").textContent =
            data.confirmed.map(item => "• " + item).join("\n");

        // UNCLEAR REQUIREMENTS
        document.getElementById("unclear").textContent =
            data.unclear.map(item => "• " + item).join("\n");

        // DETECTED AMBIGUITIES
        const ambiguities = document.getElementById("ambiguities");

        if (ambiguities) {
            ambiguities.textContent =
                data.ambiguities.length
                    ? data.ambiguities.map(item => "• " + item).join("\n")
                    : "No ambiguous words detected.";
        }

        // MISSING DECISIONS
        document.getElementById("missing").textContent =
            data.missing.length
                ? data.missing.map(item => "• " + item).join("\n")
                : "No missing decisions detected.";

        // DELIVERABLES CHECKLIST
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

        // CLIENT QUESTIONS
        document.getElementById("questions").textContent =
            data.questions.map(item => "• " + item).join("\n");

        // SHOW RESULTS
        document.getElementById("resultSection").hidden = false;

        message.textContent = "Your project brief is ready!";

        document.getElementById("resultSection").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {

        message.textContent = error.message;

    } finally {

        button.disabled = false;
        button.textContent = "Generate Project Brief";
    }
}


// ------------------------------------
// COPY COMPLETE PROJECT BRIEF
// ------------------------------------

async function copyBrief() {

    const sections = [
        ["Original Request", "original"],
        ["Project Type", "projectType"],
        ["Confirmed Requirements", "confirmed"],
        ["Unclear Requirements", "unclear"],
        ["Detected Ambiguities", "ambiguities"],
        ["Missing Decisions", "missing"],
        ["Questions to Ask the Client", "questions"]
    ];

    let brief = "";

    sections.forEach(([title, id]) => {

        const element = document.getElementById(id);

        if (element) {
            brief += title + "\n";
            brief += element.innerText + "\n\n";
        }
    });

    // ADD DELIVERABLES
    brief += "Deliverables Checklist\n";

    const tasks = document.querySelectorAll("#deliverables .task");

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
