from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow CORS for localhost and Vercel
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    character: str
    sessionId: str

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    # Dummy reply for now
    return {"reply": f"{req.character.capitalize()} received: {req.message}"}