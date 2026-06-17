"""Source adapters for ALS Scout.

Each adapter returns a list of leads. A lead is a plain dict:
  {source, id, text, title, price (int INR or None), url}
Adapters never raise into the caller for routine source-down conditions —
they return [] — but unexpected errors propagate so scout.py can log and skip.
"""
import re
import json
import xml.etree.ElementTree as ET
import requests

BROWSER_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
              "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36")

# A number after a currency token (₹ / Rs / INR), optionally with a k/lakh suffix...
CUR_RE = re.compile(r"(?:₹|rs\.?|inr)\s*([\d][\d,]*(?:\.\d+)?)\s*(k|lakh|lac|l)?", re.IGNORECASE)
# ...or a currency-less amount explicitly followed by "lakh"/"lac" (rarely a false positive).
LAKH_RE = re.compile(r"([\d][\d,]*(?:\.\d+)?)\s*(lakh|lac)\b", re.IGNORECASE)


def parse_price(text):
    """Best-effort INR price from free text. Returns int or None."""
    if not text:
        return None
    m = CUR_RE.search(text) or LAKH_RE.search(text)
    if not m:
        return None
    num = float(m.group(1).replace(",", ""))
    unit = (m.group(2) or "").lower()
    if unit == "k":
        num *= 1_000
    elif unit in ("lakh", "lac", "l"):
        num *= 100_000
    return int(num)


def telegram_leads(cfg):
    tg = cfg.get("telegram") or {}
    if not tg.get("api_id") or not tg.get("groups"):
        return []
    # Imported lazily so the other sources work even if telethon isn't installed.
    from telethon.sync import TelegramClient

    leads = []
    with TelegramClient(tg["session"], tg["api_id"], tg["api_hash"]) as client:
        for group in tg["groups"]:
            handle = group.lstrip("@").rstrip("/").split("/")[-1]
            for msg in client.iter_messages(group, limit=tg.get("limit", 50)):
                if not msg.text:
                    continue
                leads.append({
                    "source": "telegram",
                    "id": f"{handle}:{msg.id}",
                    "text": msg.text,
                    "title": None,
                    "price": parse_price(msg.text),
                    "url": f"https://t.me/{handle}/{msg.id}",
                })
    return leads


def reddit_leads(cfg):
    rc = cfg.get("reddit") or {}
    if not rc.get("client_id"):
        return []
    import praw

    reddit = praw.Reddit(
        client_id=rc["client_id"],
        client_secret=rc["client_secret"],
        user_agent=rc.get("user_agent", "als-scout/0.1"),
    )
    reddit.read_only = True
    leads = []
    for sub in rc.get("subreddits", []):
        for post in reddit.subreddit(sub).new(limit=rc.get("limit", 50)):
            text = f"{post.title}\n{post.selftext or ''}"
            leads.append({
                "source": "reddit",
                "id": post.id,
                "text": text,
                "title": post.title,
                "price": parse_price(text),
                "url": f"https://www.reddit.com{post.permalink}",
            })
    return leads


def _walk_listings(obj):
    """Recursively yield dicts that look like an OLX listing card."""
    if isinstance(obj, dict):
        if obj.get("title") and (obj.get("id") or obj.get("adId")):
            yield obj
        for v in obj.values():
            yield from _walk_listings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _walk_listings(v)


def _olx_price(item):
    p = item.get("price")
    if isinstance(p, dict):
        v = p.get("value") or p.get("amount") or {}
        if isinstance(v, dict):
            raw = v.get("raw") or v.get("value")
            try:
                return int(raw)
            except (TypeError, ValueError):
                return None
    return parse_price(item.get("title", ""))


def olx_leads(cfg):
    oc = cfg.get("olx") or {}
    if not oc.get("search_urls"):
        return []
    headers = {"User-Agent": BROWSER_UA}
    leads = []
    parsed = 0
    for url in oc["search_urls"]:
        try:
            r = requests.get(url, headers=headers, timeout=20)
            m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', r.text, re.S)
            if not m:
                continue  # got a page but no data blob — likely an anti-bot challenge
            data = json.loads(m.group(1))
        except Exception:
            continue
        parsed += 1
        seen_ids = set()
        for item in _walk_listings(data):
            aid = str(item.get("id") or item.get("adId"))
            if aid in seen_ids:
                continue
            seen_ids.add(aid)
            slug = item.get("seoUrl") or item.get("url") or ""
            leads.append({
                "source": "olx",
                "id": aid,
                "text": item.get("title", ""),
                "title": item.get("title", ""),
                "price": _olx_price(item),
                "url": slug if slug.startswith("http") else f"https://www.olx.in{slug}",
            })
    if parsed == 0:
        # Every URL failed or returned no data blob — report as blocked, not "0 leads".
        raise RuntimeError(f"all {len(oc['search_urls'])} OLX URL(s) failed or returned no data (anti-bot?)")
    return leads


def techenclave_leads(cfg):
    """TechEnclave classifieds via XenForo RSS — the strongest researched off-market
    source for the target class (3090/3090 Ti, workstations, enthusiast local sales).

    RSS avoids the HTML anti-bot challenge, but TechEnclave is behind Cloudflare and
    may 403 automated requests from some networks (notably datacenter IPs). It degrades
    to [] like OLX if blocked — verify it returns rows on first run from your machine.
    """
    tc = cfg.get("techenclave") or {}
    urls = tc.get("rss_urls")
    if not urls:
        return []
    headers = {"User-Agent": BROWSER_UA,
               "Accept": "application/rss+xml, application/xml, text/xml, */*"}
    leads = []
    ok = 0
    for url in urls:
        try:
            r = requests.get(url, headers=headers, timeout=20)
            r.raise_for_status()
            root = ET.fromstring(r.content)
        except Exception:
            continue
        ok += 1
        for item in root.findall(".//item"):
            title = (item.findtext("title") or "").strip()
            link = (item.findtext("link") or "").strip()
            desc = (item.findtext("description") or "").strip()
            guid = (item.findtext("guid") or link).strip()
            text = f"{title}\n{desc}"
            leads.append({
                "source": "techenclave",
                "id": guid or link or title,
                "text": text,
                "title": title,
                "price": parse_price(text),
                "url": link,
            })
    if ok == 0:
        # Every feed failed to fetch — report as blocked/down, not "0 leads".
        raise RuntimeError(f"all {len(urls)} TechEnclave feed(s) failed to fetch (blocked or down?)")
    return leads
