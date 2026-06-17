# ALS Acquisition Run

The single live working sheet for the ALS purchase. It holds the frozen bar, the channel probe, the lead log, and the pre-purchase validation checklist. This is the charter's "decisions log + candidate-evaluation table" instantiated now that search has begun. No other tooling is built unless a charter trigger fires.

Project shape: one-workstation acquisition (Option A). Horizon ~1–2 months. Trigger: future AIMC workload growth (processing hundreds of songs). Goal: an *exceptional* acquisition (distress / liquidation / unusual channel), not a routine discount. Local pickup strongly preferred. Used GPUs acceptable.

## Frozen bar (set before browsing — do not tune to a listing)

**Target spec:** RTX 3090 or better, 16GB+ VRAM (24GB preferred), 64GB DDR5+, modern Ryzen platform. Balanced-tier equivalent from the compute strategy.

**Budget ceiling:** ₹1.5 lakh, complete machine.

**Acquisition order of preference:** 1) used workstation, 2) refurbished workstation, 3) used custom build, 4) new prebuilt, 5) new build.

**Normal-acquisition baseline (fill in Days 1–2 — this is the denominator for "exceptional"):**

| Part | Normal used/India price | Source checked |
|---|---|---|
| GPU (used 3090 24GB) | ₹____ | |
| CPU + motherboard (Ryzen + B650) | ₹____ | |
| 64GB DDR5 | ₹____ | |
| NVMe storage | ₹____ | |
| PSU + case + cooling | ₹____ | |
| **Baseline total (normal path)** | **₹____** | |

**"Exceptional" threshold (the bar a lead must beat):** a complete machine meeting spec at **≤ ₹____** (target ~₹1.2–1.3L), **or** meaningfully above spec (4090-class, or 3090 + 128GB) at **≤ ₹1.5L**. Anything merely at or near the baseline is *not* exceptional — log it but do not let it end the search.

**Kill / decision rule:** if after ~1 month the best available lead is not materially below the normal baseline (i.e. does not beat the threshold above), ALS is unnecessary — buy via the ordinary path (refurbished or new build) and stop. The 2-week checkpoint below is the early read on this.

## Channel probe (Days 1–5)

Send the same want-to-buy query to each. The unconventional channels (1–5) are the experiment; the marketplace (6) is the control. Question being tested: **do 1–5 beat 6 on price for this machine?**

| # | Channel | Type | Contact method | Status | Best lead / price | Notes |
|---|---|---|---|---|---|---|
| 1 | IBBI / BankeAuctions / IBAPI / MSTC | Distress / insolvency | Web search of current asset lots | | | One-time yes/no: do IT-asset lots appear at all? |
| 2 | ITAD firms (Attero, Koscove, 3R, local NCR resellers) | Corporate refresh | WhatsApp / email query | | | Ask for used workstation / 3090 stock |
| 3 | Nehru Place dealers | Used / gray market | WhatsApp catalogs + 1 in-person day | | | Highest yield for local pickup + on-site test |
| 4 | Ex-mining 3090 sellers | Mining liquidation | Telegram / FB mining groups | | | Cheapest 3090; highest validation need |
| 5 | Enthusiast trade (r/bldph, r/HardwareSwapIndia, PC-hardware Telegram/Discord, FB groups) | Off-market / WTB | Post WTB with exact spec + budget | | | Surfaces sellers not actively listing |
| 6 | OLX / FB Marketplace / eBay (CONTROL) | Ordinary marketplace | Native saved-search alerts | | | Passive; the baseline to beat |

**Want-to-buy message template (reuse across channels):**
> Looking to buy locally (Delhi NCR, pickup): a desktop with RTX 3090 (or better, 24GB), 64GB DDR5, modern Ryzen, 850W+ PSU. Or a used 3090 alone. Budget up to ₹1.5L for a complete machine. Cash, immediate. Can test on-site before buying. What do you have / can you source?

## Lead log

One row per ping reviewed, append-only. **Source** and **outcome** are the two columns that matter — after a few weeks the decisive question is "which source produced the only lead worth investigating," and these two columns answer it with no analytics. Outcome is one of: `worthless` / `interesting` / `contacted` / `purchased`.

| Date | Source | Lead (1-line) | Asking ₹ | Beats bar? | Outcome | Note |
|---|---|---|---|---|---|---|
| | | | | | | |

**Source scorecard** (tally as you go — this drives every future source decision):

| Source | Pings | interesting+ |
|---|---|---|
| telegram | | |
| techenclave | | |
| reddit | | |
| olx | | |

## Pre-purchase validation (run on the best 1–2 leads, on-site — the reason local pickup matters)

Bring a USB stick with the tools below.

**GPU (used — especially ex-mining):**
- Visual: fan wear, sag, corrosion, repaste/repad signs, missing screws.
- Provenance: ask mining history; get original invoice; check manufacturer warranty by serial number.
- GPU-Z: confirm real model + VBIOS (not flashed), sensors, PCIe link speed.
- Stress 20–30 min (OCCT / FurMark / a demucs or PyTorch inference run): watch temps, throttling, artifacts.
- VRAM test (OCCT memory test) across all 24GB; verify all display outputs.

**Full system (if buying a complete machine):**
- memtest86 (RAM stability) + confirm 64GB at rated speed / XMP-EXPO on.
- CrystalDiskInfo: SSD health + TBW.
- CPU stress (OCCT/Prime95) 10–15 min, watch temps.
- Confirm PSU wattage/quality and that all components match the listing.

## 2-week checkpoint (Day 14)

- Did channels 1–5 produce any lead beating the threshold? Which channel?
- Is the best unconventional lead materially below the control (channel 6) baseline?
- Decision: continue to ~1 month, buy a beating lead now, or conclude ALS is unnecessary and acquire via the ordinary path.

**Tooling note:** build no software for this run. The only escalation that would justify code is the charter trigger "manual scanning proves too high-volume" — which the thin-supply reality makes unlikely. If a channel unexpectedly floods with trackable listings, revisit a lightweight monitor then, not now.
