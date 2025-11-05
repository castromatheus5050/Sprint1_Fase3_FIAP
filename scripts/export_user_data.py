"""
Exporta (MVP) dados de um titular por channel_user_id e channel.
Em produção, conecte no Postgres e gere JSON/ZIP. Aqui simulamos.
"""
import json, sys

def export_user(channel_user_id: str, channel: str = "telegram"):
    # TODO: conectar no Postgres e coletar sessões/mensagens/tickets
    data = {
        "user": {"channel_user_id": channel_user_id, "channel": channel},
        "sessions": [],
        "messages": [],
        "tickets": []
    }
    print(json.dumps(data, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python export_user_data.py <channel_user_id> [channel]")
        sys.exit(1)
    channel_user_id = sys.argv[1]
    channel = sys.argv[2] if len(sys.argv) > 2 else "telegram"
    export_user(channel_user_id, channel)
