from typing import Optional
import os

# Lazy import to avoid requiring packages when not used
def use_openai() -> bool:
    return bool(os.getenv("OPENAI_API_KEY") or _get_secret("OPENAI_API_KEY"))

def use_gemini() -> bool:
    return bool(os.getenv("GOOGLE_API_KEY") or _get_secret("GOOGLE_API_KEY"))

def _get_secret(name: str) -> Optional[str]:
    # Streamlit secrets if available
    try:
        import streamlit as st
        return st.secrets.get(name)  # type: ignore[attr-defined]
    except Exception:
        return None

def complete(prompt: str) -> str:
    """Return a completion from any available provider.
    Falls back to a simple rule-based reply if no API key is configured.
    """
    key = _get_secret("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY")
    if key:
        try:
            from openai import OpenAI  # type: ignore
            client = OpenAI(api_key=key)
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "system", "content": "You are a helpful career assistant."},
                          {"role": "user", "content": prompt}],
                temperature=0.4,
            )
            return resp.choices[0].message.content or "No response."
        except Exception as e:
            return f"[OpenAI error] {e}"

    key = _get_secret("GOOGLE_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if key:
        try:
            import google.generativeai as genai  # type: ignore
            genai.configure(api_key=key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            resp = model.generate_content(prompt)
            return resp.text or "No response."
        except Exception as e:
            return f"[Gemini error] {e}"

    # Fallback: simple template-based response
    return f"(Offline mode) You asked: '{prompt}'. Consider clarifying your goal, listing current skills, and targeting roles like Data Analyst, ML Engineer, or Backend Developer. Identify 3 skills to learn next and create a 30-day plan."
