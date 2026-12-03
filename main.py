import os
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODEL = os.getenv("MODEL", "claude-sonnet-5-5")
SYSTEM = "You are Shiva AI, a friendly, helpful assistant. Be clear and concise. Use markdown for code and lists."

app = FastAPI(title="Shiva AI")

class Msg(BaseModel):
    role: str = Field(pattern="^(user|assistant)$")
    content: str = Field(max_length=8000)

class Req(BaseModel):
    messages: list[Msg]

@app.post("/api/chat")
def chat(req: Req):
    msgs = [m.model_dump() for m in req.messages[-40:]]
    def gen():
        try:
            with client.messages.stream(model=MODEL, max_tokens=2000, system=SYSTEM, messages=msgs) as s:
                for t in s.text_stream:
                    yield t
        except Exception:
            yield "\n\n*Sorry, something went wrong. Please try again.*"
    return StreamingResponse(gen(), media_type="text/plain")

@app.get("/health")
def health():
    return {"ok": True}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
