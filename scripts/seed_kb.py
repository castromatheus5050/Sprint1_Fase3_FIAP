"""
Carrega uma base de conhecimento simulada (FAQs) para o RAG (MVP).
Neste MVP apenas mostramos como persistir chunks em uma estrutura simples.
"""
import os, json, uuid, datetime

KB_PATH = os.path.join(os.path.dirname(__file__), "kb.jsonl")

FAQS = [
    {"q": "Como emitir 2ª via?", "a": "Informe seu CPF e número do pedido. O sistema gera o link automaticamente."},
    {"q": "Quais canais de atendimento?", "a": "Telegram, WhatsApp (opcional) e Web Chat."},
    {"q": "Como falar com humano?", "a": "Digite 'falar com humano' ou 'atendente' para abrir um ticket."}
]

def main():
    with open(KB_PATH, "w", encoding="utf-8") as f:
        for faq in FAQS:
            chunk = {
                "id": str(uuid.uuid4()),
                "title": "FAQ",
                "source": "seed",
                "chunk": json.dumps(faq, ensure_ascii=False),
                "created_at": datetime.datetime.utcnow().isoformat() + "Z"
            }
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")
    print(f"KB salva em {KB_PATH}")

if __name__ == "__main__":
    main()
