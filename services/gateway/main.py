from fastapi import FastAPI, Request
import httpx, os

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
API = f"https://api.telegram.org/bot{BOT_TOKEN}" if BOT_TOKEN else None

app = FastAPI(title="YOUVISA Gateway")

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/telegram/webhook")
async def telegram_webhook(req: Request):
    if not API:
        return {"ok": False, "error": "TELEGRAM_BOT_TOKEN não configurado"}
    data = await req.json()
    message = data.get("message") or {}
    chat = message.get("chat") or {}
    chat_id = chat.get("id")
    text = message.get("text", "")
    reply = "Bem-vindo! (LGPD) Você consente com o uso de dados para atendimento? Responda: SIM ou NÃO." if text == "/start" else f"Você disse: {text}"
    async with httpx.AsyncClient(timeout=10) as client:
        await client.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": reply})
    return {"ok": True}
