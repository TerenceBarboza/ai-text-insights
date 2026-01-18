# AI Text Insights App

A simple AI-powered web application that analyzes user-provided text and returns a concise summary and key points. The app is built with Python and Streamlit and integrates with an LLM API to demonstrate practical AI application development.

## Features

* Paste text and receive a 2–3 sentence summary
* Extract 3–5 key points from the text
* Clean UI with clearly separated output sections
* Uses environment variables (`.env`) to securely manage API keys
* Structured JSON prompting and parsing for reliable AI output handling

## Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

## Project Structure

```
PurePython/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env   # not committed (contains API key)
```

## How to Run Locally (Windows)

1. Clone the repository:

```
git clone <your-repo-url>
cd PurePython
```

2. Create and activate a virtual environment:

```
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```
OPENAI_API_KEY=your_api_key_here
```

5. Run the app:

```
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Notes

* Do not commit your `.env` file. It is ignored via `.gitignore`.
* LLM responses may vary; the app includes safeguards to parse structured JSON output.

## Resume Description (Optional)

Built a Streamlit-based AI web app that summarizes text and extracts key insights using an LLM API, demonstrating prompt design, structured output parsing, and secure API key management.

---

This project was built as part of a focused learning path toward a junior AI engineering role.
