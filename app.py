
from flask import Flask, request, jsonify, send_from_directory
import re

app = Flask(__name__)

def generate_brief(original_request):
    text = original_request.strip()

    if len(text) < 20:
        raise ValueError("Please enter at least 20 characters.")

    sentences = [
        s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+', text)
        if s.strip()
    ]

    ambiguous_words = [
        "user-friendly", "modern", "fast", "secure",
        "easy", "better", "attractive", "simple",
        "scalable", "professional", "soon", "cheap"
    ]

    confirmed = []
    unclear = []

    for sentence in sentences:
        if any(word in sentence.lower() for word in ambiguous_words):
            unclear.append(sentence)
        else:
            confirmed.append(sentence)

    if not confirmed:
        confirmed = ["No fully confirmed requirements identified yet."]

    if not unclear:
        unclear = ["No obvious ambiguous wording detected."]

    missing = [
        "Who are the intended users?",
        "What is the project budget?",
        "What is the expected deadline?",
        "Which technology or platform should be used?",
        "What are the acceptance criteria?",
        "Who will approve the final work?"
    ]

    deliverables = [
        "Confirm project objectives and scope",
        "Identify target users",
        "Finalize functional requirements",
        "Define design and technical requirements",
        "Develop the solution",
        "Test the completed solution",
        "Deliver the final project"
    ]

    questions = [
        "Who is the target audience?",
        "What specific features are essential?",
        "Do you have any design references?",
        "What is the expected budget?",
        "When should the project be completed?",
        "How will project success be measured?"
    ]

    return {
        "original": text,
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "deliverables": deliverables,
        "questions": questions
    }


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/<path:filename>")
def static_files(filename):
    if filename in ["style.css", "script.js"]:
        return send_from_directory(".", filename)
    return "Not found", 404


@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    try:
        result = generate_brief(data.get("request", ""))
        return jsonify(result)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)
