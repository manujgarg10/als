"""Notification: push a single lead to the founder's Telegram bot DM."""
import requests


def send(cfg, lead):
    bot = cfg.get("telegram_bot") or {}
    price = f"₹{lead['price']:,}" if lead.get("price") else "price n/a"
    body = lead.get("title") or (lead.get("text") or "")[:240]
    text = (
        f"🖥️ ALS lead — {lead['source']}\n"
        f"{body}\n"
        f"{price}\n"
        f"{lead.get('url', '')}"
    )
    if not bot.get("token") or not bot.get("chat_id"):
        # No bot configured yet — fall back to stdout so dry runs still show leads.
        print("[notify:stdout]\n" + text)
        return
    resp = requests.post(
        f"https://api.telegram.org/bot{bot['token']}/sendMessage",
        json={"chat_id": bot["chat_id"], "text": text, "disable_web_page_preview": False},
        timeout=20,
    )
    resp.raise_for_status()
