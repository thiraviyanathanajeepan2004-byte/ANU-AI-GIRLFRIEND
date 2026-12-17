import os, uuid
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai

load_dotenv()
BASE = Path(__file__).parent
app = FastAPI(title="ANU AI")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
app.mount("/uploads", StaticFiles(directory=BASE / "uploads"), name="uploads")

@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")

class ChatRequest(BaseModel):
    message: str
    mode: str = "friend"
    history: list = []

@app.post("/api/chat")
def chat(body: ChatRequest):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(503, "Server admin must configure GEMINI_API_KEY.")
    try:
        client = genai.Client(api_key=key)
        persona = ("You are ANU, a fictional adult AI companion. Speak naturally and warmly. "
                   "Use Tamil when the user uses Tamil, otherwise English. Keep romance non-explicit. "
                   "Respect boundaries and never claim to be a real human.")
        mode = "friendly" if body.mode == "friend" else "romantic and gently affectionate"
        prompt = f"{persona}\nCurrent mode: {mode}.\nConversation history: {body.history[-12:]}\nUser: {body.message}"
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return {"reply": response.text or "மன்னிக்கவும், மீண்டும் முயற்சி செய்யுங்கள்."}
    except Exception as e:
        raise HTTPException(502, "AI service error. Check server configuration and API quota.")

@app.post("/api/upload")
async def upload(file: UploadFile = File(...)):
    allowed = {"image/jpeg","image/png","image/webp","video/mp4","video/webm"}
    if file.content_type not in allowed:
        raise HTTPException(415, "Only JPG, PNG, WEBP, MP4 and WEBM files are allowed.")
    data = await file.read()
    if len(data) > 20 * 1024 * 1024:
        raise HTTPException(413, "Maximum upload size is 20 MB.")
    ext = Path(file.filename or "").suffix[:10]
    name = f"{uuid.uuid4().hex}{ext}"
    (BASE / "uploads" / name).write_bytes(data)
    return {"url": f"/uploads/{name}", "filename": name}
