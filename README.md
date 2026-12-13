# BriefReady – Project Brief Generator

## 1. Project Overview
BriefReady is a web-based project brief generator that converts vague project requests into structured and actionable project briefs.

It helps clients and developers understand project requirements, identify unclear statements, and recognize missing decisions before development begins.

## 2. Key Features
- Automatic project type detection.
- Original request preservation.
- Confirmed requirement identification.
- Unclear requirement detection.
- Ambiguous word identification.
- Missing decision identification.
- Deliverables checklist.
- Questions to ask the client.
- Copy complete project brief.
- Input validation and error handling.

## 3. Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- Regular Expressions (Regex)

## 4. System Architecture
1. User enters a project request through the web interface.
2. JavaScript sends the request to the Flask backend.
3. Flask validates and processes the input.
4. The requirement analysis logic identifies confirmed and unclear requirements.
5. The backend returns structured JSON data.
6. JavaScript displays the generated project brief.

## 5. Project Structure
```text
BriefReady/
│
├── briefready_project/
│   ├── app.py
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── requirements.txt
│
├── Procfile
├── .gitignore
└── README.md
```

## 6. How to Run Locally

### Requirements
- Python 3
- pip
- VS Code (recommended)

### Installation
1. Clone the repository.
2. Open the project folder.
3. Open the terminal.
4. Run:

```bash
cd briefready_project
pip install -r requirements.txt
python app.py
```

5. Open this address in your browser:

```text
http://127.0.0.1:5000/
```

## 7. Testing
The following tests were performed:

- Successful project brief generation.
- Project type detection.
- Ambiguous word detection.
- Missing decision identification.
- Deliverables checklist generation.
- Copy complete brief functionality.
- Empty input validation.
- Short input validation.
- Page refresh without errors.
- Repeated generation testing.

## 8. Deployment
BriefReady is deployed using Render.

Live application: https://briefready-1-14vp.onrender.com/

## 9. Future Scope
- PDF export of generated briefs.
- Editable project brief sections.
- Multiple project-specific templates.
- More advanced requirement analysis.
- Client review and feedback functionality.

## 10. Conclusion
BriefReady helps transform unclear project requests into structured briefs. It reduces confusion between clients and developers and supports better project planning before development begins.
