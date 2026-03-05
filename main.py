from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import httpx
import uvicorn

from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:3000",  
    "https://francinetanzx.github.io/hsn/", 
]

# Load environment variables
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
    raise RuntimeError("Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID in .env file")

app = FastAPI(title="Telegram FastAPI Example")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    text: str

@app.post("/send-message")
async def send_message(msg: MessageRequest):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": msg.text
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, data=payload)

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail=f"Telegram API error: {response.text}")

    return {"status": "success", "response": response.json()}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)