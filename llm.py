"""
llm.py
======
The "engine swap" layer. Our app shouldn't care WHICH model service answers --
it just asks for a streamed reply. This file hides that choice behind one
function: chat_stream(messages).

  * Locally  -> we use OLLAMA (free, on your machine).  LLM_BACKEND=ollama (default)
  * In cloud -> we use GROQ  (free, fast, always-on).   LLM_BACKEND=groq

We pick the backend from an environment variable, so we never hard-code secrets
or change code between local and production. This pattern -- programming to an
interface, configuring via env vars -- is core to real AI engineering.
"""

import os

# Which engine to use. Defaults to "ollama" so your local dev keeps working.
BACKEND = os.getenv("LLM_BACKEND", "ollama").lower()

# Model names are also configurable via env vars (with sensible defaults).
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


def chat_stream(messages):
    """Yield the assistant's reply text piece-by-piece from the chosen backend.

    `messages` is a list of {"role": ..., "content": ...} dicts (system/user/assistant).
    """
    if BACKEND == "groq":
        yield from _groq_stream(messages)
    else:
        yield from _ollama_stream(messages)


def _ollama_stream(messages):
    """Stream from a local Ollama server (used during development)."""
    import ollama
    client = ollama.Client()
    for chunk in client.chat(model=OLLAMA_MODEL, messages=messages, stream=True):
        yield chunk["message"]["content"]


def _groq_stream(messages):
    """Stream from Groq's hosted API (used in production).

    Reads the key from the `ai_resume` env var (set in keys.env locally, and in
    the Render dashboard in production) and passes it explicitly to the client.
    """
    from groq import Groq
    client = Groq(api_key=os.getenv("ai_resume"))
    stream = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        stream=True,
        temperature=0.4,   # a little creativity, but stays grounded in the facts
    )
    for chunk in stream:
        piece = chunk.choices[0].delta.content
        if piece:
            yield piece
