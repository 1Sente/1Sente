"""Companion to the Sente journal article: rag-notes."""

import re

chunks = {
    "vpn/crypto": "VPN шифрование WireGuard между ноутбуком и шлюзом. Дальше HTTPS.",
    "vpn/route": "VPN маршрут к NAS проходит через домашний шлюз.",
    "db/restore": "PostgreSQL архив резервная копия. Восстановление через pg_restore.",
}

def terms(text):
    return set(re.findall(r"[\w]+", text.casefold()))

def search(question, limit=2):
    query = terms(question)
    ranked = []
    for key, text in chunks.items():
        hits = len(query & terms(text))
        if hits:
            ranked.append((-hits, key))
    ranked.sort()
    return [key for _, key in ranked[:limit]]

print(search("VPN шифрование HTTPS"))
print(search("репликация"))
