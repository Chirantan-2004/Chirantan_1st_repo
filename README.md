# AI Career Guide — Streamlit

Multi-page Streamlit app that wraps a Python GenAI backend with tools:
- 🤖 Chatbot (OpenAI or Gemini if keys provided; offline fallback)
- 📄 Resume Analyzer (keyword-based)
- 🎤 Mock Interview (toy evaluator)
- 📊 Skill Gap Analyzer
- ✉️ Email Writer
- 🧠 Mind Map generator (bullets)
- 🛠️ AI Tool suggester
- 🎯 Career Goal planner
- 🧩 Personality Quiz
- 🧪 Brainstorming Games
- 📈 Activity Tracker

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Configure API keys (optional)

In Streamlit Cloud: **Settings → Secrets**

```toml
OPENAI_API_KEY = "sk-..."
GOOGLE_API_KEY = "AIza..."
```

Locally, set environment variables instead:
```bash
export OPENAI_API_KEY=sk-...
export GOOGLE_API_KEY=AIza...
```

## Deploy on Streamlit Community Cloud

1. Push this folder to GitHub.
2. Go to https://share.streamlit.io and select your repo.
3. Main file path: `app.py`
4. Add keys in **Project → Settings → Secrets**.

## Notes
- LLM calls gracefully fall back to offline templates when no keys are found.
- You can extend logic in `backend/` and pages in `pages/` easily.
