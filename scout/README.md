# ALS Scout

The minimum viable scout for ALS. It monitors a few high-value, fragmented sources for the target machine, filters by keyword + budget, dedupes, and DMs you on Telegram only when something new matches. It exists because the opportunity space is scattered across low-signal channels and founder attention is the scarce resource — not because listing volume is high.

It is deliberately **not** a platform: no scoring engine (just a keyword/price tripwire), no dashboard, no prediction, no agents, no daily operational effort. You set it up once; thereafter you only react to pings.

## What it watches

- **Telegram** hardware trade groups (the off-market centerpiece — ephemeral posts a human scrolls past).
- **TechEnclave** classifieds via RSS (enthusiast forum; strongest researched source for the target class — 3090/workstation, often local pickup).
- **Reddit** `r/bldph`, `r/HardwareSwapIndia` (clean official API).
- **OLX** Delhi-NCR search (best-effort marketplace control; degrades gracefully if blocked).

It does **not** reach phone/relationship channels (Nehru Place dealer WhatsApp, ITAD firms, insolvency sales). Those aren't automatable and are out of scope by design.

## One-time setup

1. **Python 3.11+**, then `pip install -r requirements.txt`.
2. **Telegram read access:** get an `api_id` / `api_hash` from <https://my.telegram.org>. Join a few active Indian PC-hardware buy/sell groups (one-time — joining is all you do; the scout reads them for you).
3. **Telegram bot (notifications):** create a bot via [@BotFather](https://t.me/BotFather), copy its token. Message the bot once, then open `https://api.telegram.org/bot<token>/getUpdates` to find your `chat_id`.
4. **Reddit:** create a "script" app at <https://www.reddit.com/prefs/apps> for a free `client_id` / `client_secret`.
5. **OLX:** run your Delhi-NCR used-GPU/desktop searches in a browser (apply the location filter) and paste the result URLs.
6. `cp config.example.toml config.toml` and fill in the above. `config.toml`, the session file, and `seen.sqlite` are git-ignored — credentials never get committed.
7. **First run (interactive, once):** `python scout.py` — Telegram will prompt for your phone + login code to authorize the read session. After this it runs unattended.

## Running it

```
python scout.py
```

Prints `scanned N leads, M new match(es) sent`. With no bot configured it prints matches to stdout instead (handy for a dry run).

**Schedule it** (every ~3 hours) with cron:

```
0 */3 * * * cd /path/to/Asset-Liquidation-Scout/scout && /usr/bin/python3 scout.py >> scout.log 2>&1
```

## Tuning

Everything tunable lives in `config.toml`: `keywords`, `max_price_inr`, the group/subreddit/URL lists. Keep keywords tight — this is a high-precision instrument; missing a marginal listing is cheaper than drowning you in noise.

## When to kill it

This is the earn-complexity backstop. If after ~2 weeks the scout has surfaced nothing beating your "exceptional" bar — and OLX confirms supply is just thin — that's strong evidence the opportunity doesn't live in automatable channels. Feed that into the one-month buy/abandon decision and delete the scout. Add no new source or feature unless this version first proves it surfaces real candidates.
