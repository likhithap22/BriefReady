
from flask import Flask, request, jsonify, send_from_directory
import re

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 100 * 1024  # 100 KB


# --------------------------------
# TEXT PROCESSING
# --------------------------------

def clean_text(text):
    if not isinstance(text, str):
        raise ValueError("Please enter a valid project request.")

    text = text.strip()

    if len(text) < 20:
        raise ValueError("Please enter at least 20 characters.")

    if len(text) > 10000:
        raise ValueError("Project request must be below 10,000 characters.")

    return text


# --------------------------------
# PROJECT TYPE DETECTION
# --------------------------------

def detect_project_type(text):
    text = text.lower()

    if any(word in text for word in
           ["shopping", "ecommerce", "e-commerce", "cart", "product"]):
        return "E-commerce"

    if any(word in text for word in
           ["mobile app", "android", "ios", "mobile application"]):
        return "Mobile Application"

    if any(word in text for word in
           ["website", "web application", "web app", "web portal"]):
        return "Web Application"

    if any(word in text for word in
           ["management system", "tracking system", "dashboard"]):
        return "Management System"

    return "General Project"


# --------------------------------
# REQUIREMENT ANALYSIS
# --------------------------------

def generate_brief(original_request):

    text = clean_text(original_request)

    sentences = [
        s.strip()
        for s in re.split(r'(?<=[.!?])\s+|\n+', text)
        if s.strip()
    ]

    ambiguous_words = [
        "user-friendly", "modern", "fast", "secure",
        "easy", "better", "attractive", "simple",
        "scalable", "professional", "soon", "cheap",
        "efficient", "beautiful", "advanced",
        "high quality", "responsive", "affordable"
    ]

    confirmed = []
    unclear = []
    detected_ambiguities = []

    for sentence in sentences:

        lower_sentence = sentence.lower()

        found_words = [
            word for word in ambiguous_words
            if re.search(
                r'(?<!\w)' + re.escape(word) + r'(?!\w)',
                lower_sentence
            )
        ]

        if found_words:
            unclear.append(sentence)

            for word in found_words:
                if word not in detected_ambiguities:
                    detected_ambiguities.append(word)
        else:
            confirmed.append(sentence)

    if not confirmed:
        confirmed = [
            "No fully confirmed requirements identified yet."
        ]

    if not unclear:
        unclear = [
            "No obvious ambiguous wording detected."
        ]

    # --------------------------------
    # MISSING REQUIREMENTS
    # --------------------------------

    lower_text = text.lower()

    missing_checks = [
        ("target users", ["target users", "customers", "students",
                          "employees", "users", "audience"]),
        ("project budget", ["budget", "cost", "investment"]),
        ("expected deadline", ["deadline", "due date", "by next",
                               "within", "days", "weeks", "months"]),
        ("technology or platform", ["python", "java", "react",
                                    "flask", "android", "ios",
                                    "mysql", "technology", "platform"]),
        ("acceptance criteria", ["acceptance criteria", "success criteria",
                                 "success measured", "expected outcome"]),
        ("final approval", ["approve", "approval", "client review"])
    ]

    missing = []

    for requirement, keywords in missing_checks:

        if not any(keyword in lower_text for keyword in keywords):
            missing.append(
                "Define " + requirement + "."
            )

    # --------------------------------
    # PROJECT-SPECIFIC QUESTIONS
    # --------------------------------

    questions = []

    question_map = [
        ("users", ["target users", "customers", "students",
                   "employees", "users", "audience"],
         "Who are the intended users of this project?"),

        ("features", ["features", "functionality", "login",
                      "payment", "tracking", "dashboard"],
         "Which specific features are essential?"),

        ("budget", ["budget", "cost", "investment"],
         "What is the expected project budget?"),

        ("deadline", ["deadline", "due date", "within",
                      "days", "weeks", "months"],
         "When should the project be completed?"),

        ("technology", ["python", "java", "react", "flask",
                        "mysql", "technology", "platform"],
         "Which technologies or platforms should be used?"),

        ("design", ["design", "colour", "color", "layout",
                    "interface", "ui"],
         "Do you have any design references or preferences?"),

        ("approval", ["approve", "approval", "client review"],
         "Who will review and approve the final project?")
    ]

    for key, keywords, question in question_map:
        if not any(word in lower_text for word in keywords):
            questions.append(question)

    if not questions:
        questions.append(
            "Are there any additional requirements or expectations?"
        )

    # --------------------------------
    # DELIVERABLES
    # --------------------------------

    deliverables = [
        "Confirm project objectives and scope",
        "Identify target users",
        "Finalize functional requirements",
        "Define design and technical requirements",
        "Prepare the project development plan",
        "Develop the solution",
        "Test the completed solution",
        "Review and obtain client approval",
        "Deliver the final project"
    ]

    # --------------------------------
    # FINAL RESULT
    # --------------------------------

    return {
        "original": text,
        "project_type": detect_project_type(text),
        "confirmed": confirmed,
        "unclear": unclear,
        "ambiguities": detected_ambiguities,
        "missing": missing,
        "deliverables": deliverables,
        "questions": questions
    }


# --------------------------------
# WEBSITE ROUTES
# --------------------------------

@app.route("/")
def home():
    return send_from_directory(app.root_path, "index.html")


@app.route("/<path:filename>")
def static_files(filename):

    if filename in ["style.css", "script.js"]:
        return send_from_directory(app.root_path, filename)

    return jsonify({"error": "Page not found."}), 404


# --------------------------------
# API ROUTE
# --------------------------------

@app.route("/api/generate", methods=["POST"])
def generate():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Please send a valid JSON request."
        }), 400

    try:
        result = generate_brief(data.get("request", ""))
        return jsonify(result), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


# --------------------------------
# HEALTH CHECK
# --------------------------------

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy",
        "application": "BriefReady"
    }), 200


# --------------------------------
# ERROR HANDLING
# --------------------------------

@app.errorhandler(413)
def request_too_large(error):

    return jsonify({
        "error": "Request is too large. Please reduce the input."
    }), 413


@app.errorhandler(500)
def internal_error(error):

    return jsonify({
        "error": "Something went wrong. Please try again."
    }), 500


if __name__ == "__main__":
    app.run(debug=False)
