#!/usr/bin/env python3
"""ALS Scout — minimum viable hardware-opportunity monitor.

Reads a few high-value sources (Telegram trade groups, Reddit, OLX), filters by
keyword + budget, dedupes against past runs, and pushes new matches to Telegram.

Founder-review-only: no dashboard, no scoring, no daily effort. Run on a schedule
(cron). It only messages you when something new matches; otherwise it is silent.
"""
import sys
import sqlite3
import tomllib
from pathlib import Path

import sources
import notify

HERE = Path(__file__).parent
CONFIG = HERE / "config.toml"
DB = HERE / "seen.sqlite"


def load_config():
    if not CONFIG.exists():
        sys.exit(f"missing {CONFIG} — copy config.example.toml to config.toml and fill it in")
    with open(CONFIG, "rb") as f:
        return tomllib.load(f)


def db():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS seen (key TEXT PRIMARY KEY, ts TEXT)")
    return con


def matches(lead, keywords, max_price, exclude=()):
    text = (lead.get("text") or "").lower()
    if not any(k.lower() in text for k in keywords):
        return False
    # Accessory/parts exclusion: accessories declare themselves in the title (e.g.
    # "PCIE Riser Card..."), so check the title where we have one and fall back to the
    # full text for sources without one (Telegram). Include matches on full text for
    # recall; exclude matches on the title for precision.
    hay = (lead.get("title") or lead.get("text") or "").lower()
    if any(x.lower() in hay for x in exclude):
        return False
    price = lead.get("price")
    if price is not None and price > max_price:
        return False
    return True


# (name, adapter, is-configured predicate). The predicate mirrors each adapter's own
# guard so collect() can tell "not configured" apart from "configured but returned 0".
SOURCES = (
    ("telegram", sources.telegram_leads,
     lambda c: bool((c.get("telegram") or {}).get("api_id") and (c.get("telegram") or {}).get("groups"))),
    ("techenclave", sources.techenclave_leads,
     lambda c: bool((c.get("techenclave") or {}).get("rss_urls"))),
    ("reddit", sources.reddit_leads,
     lambda c: bool((c.get("reddit") or {}).get("client_id"))),
    ("olx", sources.olx_leads,
     lambda c: bool((c.get("olx") or {}).get("search_urls"))),
)


def collect(cfg):
    """Run each source and print a one-line status for it, so a healthy source is
    visibly distinct from one that is unconfigured, blocked, or genuinely empty."""
    leads = []
    print("sources:")
    for name, fn, configured in SOURCES:
        if not configured(cfg):
            print(f"  {name}: skipped (not configured)")
            continue
        try:
            got = fn(cfg)
        except Exception as e:
            # An adapter raises only on hard failure (e.g. all fetches blocked).
            print(f"  {name}: ERROR — {e}")
            continue
        print(f"  {name}: {len(got)} leads")
        leads += got
    return leads


def main():
    cfg = load_config()
    flt = cfg["filter"]
    keywords, max_price = flt["keywords"], flt["max_price_inr"]
    exclude = flt.get("exclude", [])

    leads = collect(cfg)
    con = db()
    sent = 0
    for lead in leads:
        if not matches(lead, keywords, max_price, exclude):
            continue
        key = f"{lead['source']}:{lead['id']}"
        if con.execute("SELECT 1 FROM seen WHERE key=?", (key,)).fetchone():
            continue
        try:
            notify.send(cfg, lead)
        except Exception as e:
            # Don't mark as seen — retry on the next run rather than lose the lead.
            print(f"[notify] failed for {key}: {e}", file=sys.stderr)
            continue
        con.execute("INSERT INTO seen (key, ts) VALUES (?, datetime('now'))", (key,))
        con.commit()
        sent += 1
    print(f"scanned {len(leads)} leads, {sent} new match(es) sent")


if __name__ == "__main__":
    main()
