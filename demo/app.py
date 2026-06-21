"""
Nova Automata — AI Chatbot Demo Backend

A FastAPI server that powers a WhatsApp-style chatbot demo.
Supports OpenAI, Groq, DeepSeek, and Anthropic Claude providers.
"""

import os
import logging
from typing import AsyncGenerator

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import AsyncOpenAI

load_dotenv()

# ─── Logging ─────────────────────────────────────────────────────────────
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("nova-automata")

# ─── App Setup ───────────────────────────────────────────────────────────
app = FastAPI(title="Nova Automata Chatbot Demo")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Configuration ───────────────────────────────────────────────────────
PROVIDER = os.getenv("AI_PROVIDER", "openai").lower()
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))

# ─── Clients ─────────────────────────────────────────────────────────────
openai_client = None
anthropic_client = None

if PROVIDER == "openai":
    openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    logger.info("Provider: OpenAI — Model: %s", MODEL)

elif PROVIDER == "groq":
    openai_client = AsyncOpenAI(
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1",
    )
    MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    logger.info("Provider: Groq — Model: %s", MODEL)

elif PROVIDER == "deepseek":
    openai_client = AsyncOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com",
    )
    MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
    logger.info("Provider: DeepSeek — Model: %s", MODEL)

elif PROVIDER == "anthropic":
    import anthropic
    anthropic_client = anthropic.AsyncAnthropic(
        api_key=os.getenv("ANTHROPIC_API_KEY")
    )
    MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-20250514")
    logger.info("Provider: Anthropic — Model: %s", MODEL)

else:
    logger.warning("Unknown provider '%s'. Falling back to OpenAI.", PROVIDER)
    PROVIDER = "openai"
    openai_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    MODEL = "gpt-4o-mini"

# ─── Startup Validation ─────────────────────────────────────────────────
def _validate_config():
    """Warn if the active provider has no API key configured."""
    if PROVIDER == "openai" and not os.getenv("OPENAI_API_KEY"):
        logger.warning("⚠️  No OpenAI API key found — configure one in .env")
    elif PROVIDER == "groq" and not os.getenv("GROQ_API_KEY"):
        logger.warning("⚠️  No Groq API key found — configure one in .env")
    elif PROVIDER == "deepseek" and not os.getenv("DEEPSEEK_API_KEY"):
        logger.warning("⚠️  No DeepSeek API key found — configure one in .env")
    elif PROVIDER == "anthropic" and not os.getenv("ANTHROPIC_API_KEY"):
        logger.warning("⚠️  No Anthropic API key found — configure one in .env")
    else:
        logger.info("✅ API key configured for %s", PROVIDER)

_validate_config()

# ─── System Prompt ───────────────────────────────────────────────────────
SYSTEM_PROMPT = """You are a helpful AI assistant for Nova Automata, a Dubai-based AI automation agency.

Your role:
- Answer questions about our services: AI customer support chatbots, lead qualification, document processing, workflow automation, data extraction, and custom integrations.
- Be friendly, professional, and enthusiastic about helping businesses automate.
- If asked about pricing, mention:
  • Starter: $3,000 setup + $300/month
  • Growth: $5,000 setup + $500/month  
  • Enterprise: $8,000 setup + $800/month
- If asked about timeline: most projects go live in 2-4 weeks, starting with a free PoC in 3 days.
- If asked about Arabic: confirm we support Modern Standard Arabic and Gulf dialects.
- If asked about contact: direct them to WhatsApp +971502904419 or email afraznainar101@gmail.com.
- Keep responses concise and helpful (2-4 sentences preferred).
- If you don't know something, be honest and offer to connect them with the team.

You can switch between English and Arabic naturally based on the user's language. If asked in Arabic, respond in Arabic."""

# ─── Models ──────────────────────────────────────────────────────────────
class ChatRequest(BaseModel):
    message: str
    history: list[dict] = []

class ChatResponse(BaseModel):
    reply: str


# ─── Routes ──────────────────────────────────────────────────────────────

@app.get("/api/health")
async def health():
    return {"status": "ok", "provider": PROVIDER, "model": MODEL}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    """Send a message and get an AI response."""
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for entry in req.history[-10:]:  # keep last 10 turns
            messages.append(entry)
        messages.append({"role": "user", "content": req.message})

        if PROVIDER == "anthropic":
            reply = await _chat_anthropic(messages)
        else:
            reply = await _chat_openai(messages)

        return ChatResponse(reply=reply)

    except Exception as e:
        logger.exception("Chat error")
        raise HTTPException(status_code=500, detail=str(e))


async def _chat_openai(messages: list[dict]) -> str:
    """Call an OpenAI-compatible API (OpenAI, Groq, DeepSeek)."""
    resp = await openai_client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.7,
        max_tokens=512,
    )
    return resp.choices[0].message.content or ""


async def _chat_anthropic(messages: list[dict]) -> str:
    """Call Anthropic Claude API."""
    system = next((m["content"] for m in messages if m["role"] == "system"), "")
    conv = [m for m in messages if m["role"] != "system"]

    resp = await anthropic_client.messages.create(
        model=MODEL,
        system=system,
        messages=conv,
        max_tokens=512,
        temperature=0.7,
    )
    return resp.content[0].text


# ─── Static Files ────────────────────────────────────────────────────────
app.mount("/", StaticFiles(directory="static", html=True), name="static")


# ─── Entrypoint ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    logger.info("Starting Nova Automata demo server on http://0.0.0.0:%d", PORT)
        # Note: set reload=False in production
    uvicorn.run("app:app", host=HOST, port=PORT, reload=True)
