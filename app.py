"""
app.py
======
The backend. This is a small web server built with FastAPI. It does two things:

  1. Serves the chat web page (static/index.html) at the root URL "/".
  2. Exposes a "/chat" endpoint that the page calls every time a visitor asks
     a question. It forwards the question (plus the system prompt and recent
     conversation) to Ollama, and STREAMS the answer back word-by-word so the
     visitor sees the reply appear live instead of staring at a blank screen.

Run it with:   uvicorn app:app --reload
Then open:     http://localhost:8000
"""

# Load local secrets from keys.env (if present) BEFORE importing anything that
# reads env vars. In the cloud there's no keys.env -- Render injects the vars
# directly -- so this line simply does nothing there. (Industry standard: keep
# secrets in env vars / a gitignored .env, never in code.)
from dotenv import load_dotenv
load_dotenv("keys.env")

from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from prompt import build_system_prompt
from llm import chat_stream   # auto-picks Ollama (local) or Groq (cloud)

# ---- Configuration ----------------------------------------------------------
# Build the system prompt ONCE at startup (the resume doesn't change per request).
SYSTEM_PROMPT = build_system_prompt()

# ---- The web app -------------------------------------------------------------
app = FastAPI(title="Sayantan's AI Resume")


class ChatRequest(BaseModel):
    """The shape of the JSON the browser sends us.

    `message` is the new question. `history` is the recent back-and-forth so
    the model can handle follow-up questions like "tell me more about that".
    """
    message: str
    history: list[dict] = []   # e.g. [{"role": "user", "content": "..."}, ...]


@app.post("/chat")
def chat(req: ChatRequest):
    """Receive a question, ask Ollama, stream the answer back as plain text."""

    # Assemble the conversation we send to the model:
    #   1) the system prompt (persona + rules + resume facts)
    #   2) the recent history (so follow-ups have context)
    #   3) the new user message
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += req.history[-6:]          # keep only the last few turns (speed)
    messages.append({"role": "user", "content": req.message})

    # chat_stream yields the answer piece-by-piece from whichever backend is active.
    # StreamingResponse sends each piece to the browser immediately.
    return StreamingResponse(chat_stream(messages), media_type="text/plain")


@app.get("/profile")
def profile():
    """Lightweight public profile data for the landing page hero.

    The page fetches this on load so the name/title/skills/stats always match
    resume_data.py (single source of truth) -- no duplicated text to keep in sync.
    """
    from resume_data import RESUME
    return {
        "name": RESUME["name"],
        "title": RESUME["title"],
        "location": RESUME["location"],
        "experience": RESUME["total_experience"],
        "summary": RESUME["summary"],
        "skills": RESUME["skills"][:9],
        "num_projects": len(RESUME["projects"]),
        "email": RESUME["contact"]["email"],
        "status": RESUME.get("availability", {}).get("job_search_status", ""),
        "links": {k: v for k, v in RESUME.get("links", {}).items() if v},
    }


# Serve the chat page at "/". (Defined before mounting static files so "/" hits this.)
@app.get("/")
def home():
    return FileResponse("static/index.html")


# Make everything in the static/ folder reachable (css/js/images if we add them later).
app.mount("/static", StaticFiles(directory="static"), name="static")