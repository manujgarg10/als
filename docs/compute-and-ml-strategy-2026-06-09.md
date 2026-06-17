# Compute & ML Strategy — Deferral Decision — 2026-06-09

## The question

The project lead is on a ~10-year-old MacBook Air and asked: at what point does the project need ML compute — across the three layers (Song / Musician / Practice Intelligence) — and what form should it take: a local custom workstation build, cloud, or hybrid? Does it need to be prepared for now?

This record captures the reasoning so it does not have to be re-derived when the question resurfaces.

> **Note on this document's history.** The first version of this record (same day) recommended "Apple Silicon, max the unified RAM." That was walked back the same day after (a) the price reality of Apple's Max-tier/64 GB cliff and (b) an architecture pressure-test (relayed via ChatGPT). The walk-back is preserved below rather than erased — it is itself part of the reasoning. See **Reconsideration**.

## Decision

1. **Do not build or buy a local ML *training* rig (cluster / multi-GPU).** There is no training workload and no training data; pre-building optimizes the resource the project is least short on.
2. **Buy a single-GPU desktop workhorse now, and keep the MacBook Air for portability.** The desktop is the value choice *and* the architecturally-aligned choice (see Reconsideration). Run **Ubuntu**. The Air stays the mobile/demo machine; the lead tunnels into the desktop for heavy work.
3. **Make the desktop a shared, remote-accessible compute + *data* host — but keep the *environment* defined in code.** Remote engineering resources (e.g. the intern) SSH / VS Code Remote in and run the pipeline against the audio + corpus that live there — no 1.3 GB asset transfer. The box is the canonical home of the *data* (audio + ground-truth corpus, backed up); it is **not** the canonical *environment*. The environment is a devcontainer + pinned deps reproducible on any machine or cloud host — the box is the convenient default place to run it, not a source of hidden state. (See Red-team pass 2, §1.)
4. **For any future ML training/fine-tuning, rent cloud GPUs by the hour first.** The single desktop GPU covers light, routine training (recommenders/rankers); only a hypothetical *heavy* audio-model effort needs more, and that starts in the cloud. Build out further only on sustained, proven need.
5. **The reasoning-heavy upper layers are an architecture decision, not a compute one:** the decision layer stays auditable and evaluable; an LLM (API, provider-agnostic) is confined to language and open-ended reasoning. At maturity the decision layer becomes *learned but light* — see below.

## Reconsideration (2026-06-09) — why the hardware lean flipped from Mac to desktop

Two independent pressures, pointing the same way:

**1. Price + workload reality.** Apple bundles 64/128 GB behind the top chip tier (M-Max) at punishing margins — a 64 GB MacBook Pro runs ~$3–4k. The original "max the RAM" advice was **self-contradicting**: it justified 64 GB with "headroom for local-LLM experimentation," but this same document's architecture says the LLM layer is API-based. The real workload (backend + demucs/madmom **inference** + Expo + Claude Code) needs ~16–32 GB, not 64. Worse, the Mac's heaviest task here — demucs/PyTorch inference — runs *faster on CUDA* than on Apple MPS. So the Mac premium buys headroom for a path the project has chosen not to take, while being slower at the path it has.

**2. Architecture pressure-test (relayed via ChatGPT).** It correctly flagged an over-claim: the first draft framed "deterministic decision layer" as if it meant *hand-written rules forever*. Corrected position below. The relevant consequence for hardware: the learning that will enter the decision layer is **recommender-scale, and CUDA-native** — which makes a single-NVIDIA-GPU desktop the correctly *aligned* hedge, not just the cheaper box. A maxed Mac is the worst fit for that future: most expensive and locked out of CUDA.

**Counterweights, kept honest:** a desktop isn't portable (resolved: keep the Air + tunnel in); and the stack currently has macOS-specific pins. The latter actually *favors* Linux — the `requirements.txt` pain (llvmlite/numba macOS-x86 wheels, the madmom build dance) is largely Mac-specific and tends to evaporate on Ubuntu, the ML default. One-time environment re-validation is the cost.

## Where ML actually lives in the three layers

| Layer | ML present? | Kind | Compute implication |
|-------|-------------|------|---------------------|
| **Song Intelligence** (signal extraction) | Yes, already | madmom (chord/beat), demucs (separation) — deep nets run as **frozen pre-trained inference** | CPU works; a CUDA GPU accelerates it (faster than Mac MPS). *Inference, not training.* demucs is the heaviest current item. |
| **Song Intelligence** (the hard part) | **No** | Cycle/section detection, normalization, chart construction (Phases 15–21) are **heuristic/algorithmic** | A competent CPU. This is where the novel, hard work has lived. |
| **Musician Intelligence** (future) | Some | Skill/mistake modeling over small per-user structured data — lightweight ML or heuristics; possibly real-time audio inference later (still pre-trained) | Trivial-to-modest. Endpoint ≈ *structured state + lightweight ML*, not a large learned model. |
| **Practice Intelligence** (future) | Yes — learned **and** LLM | Sequencing/recommendation → learned ranking/recommendation models; explanation/Q&A → frontier LLM via API | Recommender training is **light** (single GPU/CPU, minutes–hours). LLM = API spend. |

**Pattern:** the heavy ML the project relies on is *other people's pre-trained models* (madmom/demucs inference) and the *LLM API* (upper-layer language). The ML the project will *train itself* is recommender-scale and light. Neither requires training infrastructure. The center of gravity stays representation engineering, recommendation logic, and product — even at maturity.

## Two independent reasons not to pre-build a training rig

1. **No workload.** No model is being trained; every recent phase deliberately froze the observers (see `observer-alignment-2026-05-28.md`, Phase 11 observer caching).
2. **No data.** A domain model would need a large *labeled* corpus. The project has ~28 hand-graded songs and is onboarding an intern to *start* building ground truth. **Labeled data is the binding constraint, not compute** — and by the time the data exists, today's GPU would be a generation stale.

## Hardware recommendation — the build

**Desktop workhorse + a *current* portable.** The portable is the mobility/demo machine; the desktop is the always-on, remote-accessible **compute + data host**. The portable tunnels into the desktop (SSH / VS Code Remote / Mosh) for anything heavy. The desktop is the canonical home of the **data** (audio + ground-truth corpus, backed up) and the convenient default place to run the **environment** — but the environment itself is defined in code (devcontainer + pinned deps), reproducible on the portable, a fresh box, or a cloud instance. Collaborators connect in rather than each reproducing a 1.3 GB + madmom-build setup locally; this retires the asset-transfer/setup friction noted in the intern onboarding **without** making the box a single point of hidden state.

**On the portable:** "keep the Air" means keep a *current* portable, not the 10-year-old one — that machine is itself end-of-life and is a real founder-workflow bottleneck today (demos, musician sessions, travel, product work). A **base current MacBook Air (M-series, 16–24 GB)** is an excellent fit: silent, light, all-day battery, and powerful enough to run the mobile app + backend for an *offline* demo when there's no network to tunnel over. Budget for it alongside the desktop — it is not just a dumb terminal.

### Bill of materials (three tiers)

Prices are approximate USD as of mid-2026 and **volatile** — the GPU especially. Treat as ratios, not quotes. **Ubuntu 24.04 LTS** in every tier.

| Component | Ideal (~$3.8–4.8k) | **Balanced — recommended (~$2.2–3.0k)** | Floor (~$1.3–1.7k) |
|-----------|--------------------|------------------------------------------|--------------------|
| **GPU** | RTX 5090 32 GB (~$2.2–2.8k) | **RTX 4090 24 GB** (new ~$1.8k / used ~$1.3k) | **Used RTX 3090 24 GB** (~$0.7–0.9k) |
| **CPU** | Ryzen 9 9950X (16c) ~$550 | Ryzen 9 7900X (12c) ~$350 | Ryzen 7 7700 (8c) ~$280 |
| **RAM** | 128 GB DDR5 ~$350 | 64 GB DDR5 ~$180 | 64 GB DDR5 ~$180 |
| **Mobo** | X670E ~$300 | B650E ~$200 | B650 ~$160 |
| **Storage** | 2 TB Gen4 NVMe + 4 TB SATA ~$400 | 2 TB Gen4 NVMe ~$150 | 1 TB NVMe (add later) ~$80 |
| **PSU** | 1000 W Platinum ~$200 | 850–1000 W Gold ~$150 | 850 W Gold ~$120 |
| **Cooling + case** | quality AIO + airflow case ~$300 | air/AIO + case ~$200 | air + case ~$150 |
| **UPS** | 1000–1500 VA ~$150 | ~$130 | optional |

**The Balanced tier is the recommendation.** A 24 GB RTX 4090 covers everything this project plausibly needs — fast demucs/PyTorch inference, light recommender/ranking training, and comfortable local-LLM experimentation — without the 5090 premium. 64 GB RAM is ample for a shared inference+data box.

### What can be compromised, and how far (cut in this order)

1. **CPU — cut first, freely.** 16c → 12c → 8c saves ~$270 with near-zero impact; the GPU does the heavy lifting. **Floor: 8 cores.**
2. **RAM — 128 → 64 GB is fine.** Only go 128 if you'll run large local LLMs *alongside* everything else. **Floor: 32 GB** (tight for an always-on shared box — hold 64 if you can).
3. **Storage — start small, add later.** The audio corpus is tiny (1.3 GB; even 1,000 songs is tens of GB). 1 TB NVMe now, add drives when needed — the cheapest, most incremental upgrade. Don't overspend upfront.
4. **GPU generation — a value lever, not a capability cut, *as long as VRAM holds*.** 5090 → 4090 → **used 3090** all keep 24 GB. A used 3090 is the single best value move (keeps VRAM, ~half the GPU cost); the only real cost is no warranty — buy from a reputable seller.
5. **UPS / case / cooling — mid-tier is fine.**

**Do NOT compromise on:**
- **VRAM — but be honest that 24 GB is optionality, not a known requirement.** *Every current and near-term workload* (demucs/madmom inference, recommender-scale training) fits comfortably in **16 GB** — that is the true capability floor. 24 GB buys a *cheap hedge* against uncertainty: local open-weight LLM experimentation, larger-context inference, and any learned-representation work (see Red-team pass 2, §4). The hedge is cheap precisely because a **used RTX 3090 (24 GB) often costs the same or less than a new 16 GB card** — so take the 24 GB *via used-3090 value*, not by paying 4090/5090 prices *for the VRAM alone*. If you are disciplined about buying only for known workloads, 16 GB is fully defensible. Do not go below 16 GB.
- **PSU quality** — it protects every other component.
- **Wired networking** — this is a server you tunnel into.

## Procurement & timing — when to buy, how long you can wait

**No ML-training deadline forces this purchase.** The forcing functions are operational:
1. The Air is *already* a daily-dev bottleneck (10 years old).
2. **The intern may need a shared box to tunnel into** — this is the concrete near-term trigger.
3. demucs/eval runtimes as the corpus grows (partly mitigated by the observer cache).

**How long you can wait:** comfortably weeks-to-a-couple-months. The representation work (Phases 15–21) is CPU/heuristic and light — the Air can carry it. There is **no point in the near term where the project stalls** without the desktop.

**The scheduling rule:** time the purchase to land **just before the intern ramps**, so Suvas tunnels in from day one and you skip the 1.3 GB asset-transfer problem entirely. If the intern start date is fuzzy, there's no urgency — but don't let it slip *past* his ramp.

**Market timing:** the GPU is the only volatile line item (AI demand, new-gen launches). Don't try to time the market, but if you're not urgent, a few weeks' patience can help: used 3090/4090 prices soften as 50-series supply normalizes, and sales windows recur. Buy the non-GPU parts anytime; watch the GPU.

## IT & operations (the tactical layer)

- **Remote access — use Tailscale.** A WireGuard mesh (Tailscale/Headscale) is the modern best practice: secure access from anywhere with **no port-forwarding and no SSH exposed to the public internet**. Add Suvas to your tailnet; he connects with least privilege. Layer SSH keys (no passwords), **VS Code Remote-SSH** for dev, and Mosh for flaky links. If you ever must expose SSH directly: key-only auth + `fail2ban` + non-standard port — but Tailscale makes that unnecessary.
- **User accounts & isolation.** Suvas gets his own **non-sudo** user; corpus/code are group-readable; he cannot wipe data. Consider a **Docker/devcontainer** so every collaborator shares one reproducible environment (also de-risks the Linux migration below).
- **Backup — now genuinely material.** The box holds the canonical audio + **the labeled ground-truth corpus**, which is *expensive to recreate* (musician hours — see the ground-truth strategy doc). Run **3-2-1**: code is already offsite in git ✓; automate the audio + ground truth to a cloud bucket (`rclone` → Backblaze B2 / S3) **and** a second local drive. RAID is optional (it buys uptime, not safety) — **backup matters more than RAID.**
- **Power & reliability.** A UPS gives clean shutdown on outage (protects an always-on box and data integrity). Electricity for a 24/7 box is ~$10–20/mo. Put it somewhere fan noise is acceptable.
- **OS & stack.** Ubuntu 24.04 LTS; NVIDIA proprietary driver + CUDA toolkit; Python via `uv`/conda.
- **Build vs. prebuilt.** Self-build is cheapest and a genuinely good onboarding project for Suvas (FTC-robotics/hardware background) — budget a day, accept no single-vendor warranty. A system integrator (spec'd as above) costs ~10–20 % more but saves time and bundles warranty/support. Given the lead is time-constrained, either an SI build or a self-build-with-Suvas is reasonable.

## Pre-purchase open question — the largest technical risk, and how to retire it *before* buying

This is the biggest technical risk in the plan, and it splits into two questions with **different** confidence levels:

1. **"Will the stack run on Linux?" — high confidence, low risk.** The stack is mainstream Python ML (librosa, scipy, soundfile, PyTorch/demucs, madmom, FastAPI, music21). Linux is the *reference* platform for all of it. The specific friction in `requirements.txt` — the `numba`/`llvmlite` pin and the `madmom --no-build-isolation` dance — are **macOS-Intel-wheel artifacts that should disappear on Linux x86_64**, where those wheels are first-class. Evidence is strong that Linux is *easier*, not harder.
2. **"Will it reproduce the *same outputs*?" — genuinely uncertain, moderate risk.** The pipeline is an NN-inference (madmom) + STFT chain, and **cross-platform numerical determinism is not guaranteed** (different BLAS, madmom build, numpy version can shift chord labels at the margin). A flipped borderline chord can cascade through cycle/section detection and move a *near-threshold* song (Comfortably Numb 0.75, Wild Thing 0.75) across a boundary. So an exact **96/96** match is the wrong bar — the right outcome is: *characterize the diff, and if it is numerical rather than a bug, re-baseline on Linux* (a DC-008 schema-migration-style rebaseline).

**Corrected sequencing (ChatGPT's procedural point, accepted):** validate **before** the hardware architecture is treated as settled — and you can do this for a few dollars *without buying anything*. Spin up a **cheap cloud Linux GPU instance** (RunPod/Lambda, an hour or two), reproduce the devcontainer, run the harness, and characterize the output diff vs. the macOS baseline. This retires the risk *pre-purchase* rather than discovering it after the box is on your desk. Claude can drive it. Until this is done, treat the desktop architecture as **recommended-pending-validation**, not settled.

## Cloud / hybrid posture

**Hybrid, weighted to a local desktop + API:**
- **Local Ubuntu desktop (one GPU)** — dev, full pipeline, all inference, and any light recommender/ ranking training as the upper layers mature. *Buy now.*
- **Frontier LLM API (provider-agnostic)** — upper-layer language/reasoning. Dollars, not hardware.
- **Cloud GPU on demand** (Lambda / RunPod / Vast / spot A100–H100) — only for a hypothetical *heavy* audio-model training effort, rented not owned. A second/owned heavy GPU is justified only after sustained rental cost proves a recurring need.

## Upper-layer reasoning: architecture, with an explicit bias disclosure

> This recommendation was produced by Claude. The vendor preference below is deliberately discounted; the defensible position is provider-agnostic.

**Corrected framing (the over-claim the pressure-test caught):** "deterministic decision layer" does **not** mean hand-written rules forever. The value being defended is that the decision layer stays **auditable, evaluable, and guardrailed** — which is *not* mutually exclusive with learned components. "Learned" ≠ "unexplainable."

The upper layers decompose into two jobs that want different tools:

1. **The decisions** (which section is failing, what to practice next, performance-readiness) — a recommendation/sequencing problem. *Today and near-term:* deterministic logic + learned auxiliary signals (you lack the data for learned policies anyway, and interpretability builds trust). *At maturity* (thousands of musicians, outcome + intervention data): learned **ranking / recommendation / readiness / difficulty** models move from auxiliary to **core decision machinery**. To assume otherwise is to assume music-practice recommendation is immune to the dynamic that reshaped every other recommendation domain. The mature shape is the standard one: **learned models propose; deterministic guardrails + explainability constrain and justify.** Auditable, but learned. *Crucially, this learning is recommender-scale — small models, single-GPU/CPU, light.*
2. **The language & open-ended reasoning** (decision → musician-facing prose; free-form Q&A; bootstrapping before training data exists) — **an LLM genuinely wins here.** Keep it confined to this slice, behind a **provider-agnostic interface** so the specific vendor is swappable. Claude is a reasonable *default* (existing ecosystem; strong grounded/instruction-following output), not a commitment. Re-evaluate per task for **cost at volume**, **audio-native tasks** (real-time play analysis — check GPT/Gemini realtime-audio), and **high-volume/privacy** sub-tasks where a **local open-weight model** (Llama/Qwen) on the desktop is a legitimate cost lever.

**Net:** training becomes *strategically routine* at maturity (recommenders in the decision layer) but stays *computationally light*; the only heavy-compute path is audio-model fine-tuning, which remains gated on a labeled corpus. The architecture does **not** imply a training-infrastructure future.

## Revisit triggers (when this decision should be reopened)

- A labeled audio corpus exists **and** pre-trained chord/structure/separation models are judged *fundamentally* insufficient for the trust bar → audio fine-tuning (cloud first, then maybe one owned GPU). Gated on the ground-truth corpus that is not yet built — a *watch-for-it*, not a *prepare-for-it*; it will arrive with months of warning.
- Recommender/ranking retraining becomes frequent or large enough that cloud rental exceeds the amortized cost of a second owned GPU → buy *one* card, not a cluster.
- A real-time on-device play-analysis feature at scale needs custom quantized models → training/ optimization compute.
- Cost/privacy pushes the LLM language layer onto a fine-tuned local open-weight model → fine-tuning compute.
- Inference latency/throughput on the single desktop GPU becomes a product bottleneck as the corpus or user base grows.
- **Learned Song Intelligence becomes strategically important** (song/structure embeddings, learned difficulty/transferability spaces — see Red-team pass 2, §3). This is the path most likely to want *more than one GPU for training bursts* — but still **cloud-rental, not an owned cluster**, and still gated on the labeled corpus.

(Note: every trigger except a hypothetical *heavy* audio-training effort points to **one GPU or cloud rental**, not "ML infrastructure." The bar for owned infra is specifically *recurring, heavy, predictable* training cost.)

## Red-team pass 2 (2026-06-10) — second external review

A second red-team (relayed via ChatGPT) endorsed the corrected architecture and pressed five further points. Where it was right, the corrections are folded into the sections above; the net-new content lives here. Verdict: it was right on the point it was least sure of (§1), and surfaced one genuine blind spot (§3).

**§1 — "Canonical workstation" is the wrong frame (conceded, strongly).** The reviewer's distinction is correct and important: a *shared compute resource* is fine; a machine becoming the *canonical development environment* is an anti-pattern for a project built on reproducibility and regression discipline — it invites hidden state. **Adopted:** environment defined in code (devcontainer + pinned deps), reproducible on any host; the desktop is the shared **compute + data host** and the convenient default place to run that environment, not its definition. Only the *data* (audio + corpus) is canonically *located* on the box — and it is backed up and versioned, so even that is not a single point of failure. The inline framing (Decision §3, Hardware intro) was rewritten accordingly.

**§2 — Portability / founder workflow was undervalued (conceded).** "Keep the Air" was sloppy: the 10-year-old Air is itself end-of-life and a real founder-workflow bottleneck *now*. Corrected in the Hardware section — the recommendation is desktop **+ a current portable** (a base M-series MacBook Air is ideal: silent, all-day, and able to run the app+backend for an *offline* demo). The portable is a first-class founder tool, not a terminal. The structure (heavy work on the desktop, mobility on the portable) holds; the spec of the portable was the fix.

**§3 — Blind spot: learned Song Intelligence (the most valuable catch).** The original framing offered three paths (heuristic Song Intelligence / recommender-scale upper layers / heavy audio training) and missed a fourth: **learned representations *within* Song Intelligence** — song/structure embeddings, self-supervised structural models, learned difficulty/transferability spaces. This is neither recommender-scale nor foundation-scale; it is **mid-scale**.
- *Probability:* **moderate** (call it ~25–40% over a multi-year horizon) — higher than heavy audio training, lower than the recommender path. It is *thematically aligned* with the project's recurring problem (telling real structure from noise is exactly what learned representations can help with), so it cannot be dismissed.
- *Tension:* it sits against the project's stated value of *explainability over heuristics* — adopting it is a values decision, not merely a capability one.
- *Compute implication:* this is the path that **most stresses** the "one GPU is enough" conclusion — a learned-representation training run may want multi-GPU bursts. But the conclusion still holds: training is **cloud-rental** (bursty, not continuous), and *inference* of such a model is light enough for the desktop. It justifies occasional cloud multi-GPU, **not** an owned cluster. And like every other path, it is **gated on the labeled corpus** — which loops back to "data is the binding constraint." Added as a revisit trigger.

**§4 — 24 GB VRAM is optionality, not a requirement (conceded, stated plainly).** Every known/near-term workload fits in 16 GB; 24 GB is a *cheap hedge* (and cheap specifically via a used 3090). The Hardware section now says this outright rather than implying 24 GB is a hard floor.

**§5 — Compute stays light, but *operational* complexity does not (accepted nuance).** "Computationally light" was conflated with "simple." A maturing recommendation stack accretes real **MLOps** surface — data/feature pipelines, experiment tracking, retraining schedules, online evaluation, a model registry, drift monitoring. This does **not** change the *hardware* conclusion (still no rig), but it relocates the future cost from *silicon* to *engineering/ops*, and is where the project's evaluation discipline will have to extend. Flagged so it is not a surprise: the binding future constraints are **data first, then operational maturity** — compute is third.

## Detecting the representation ceiling (the strategically important branch)

Both red-team passes converged on one question that outlives the hardware decision: **what observable evidence would tell us the next ~20% of quality requires *learned representations inside Song Intelligence*, rather than better heuristics, evaluation, or a better observer?** Pre-registering the signals now is what lets us avoid *both* failure modes — jumping to learned representations prematurely, and clinging to deterministic ones past diminishing returns.

**First, a reframe that splits the question in two.** The front end is **already learned** — madmom is a CNN+CRF; chord detection is pre-trained inference, not a deterministic rule. The project's deterministic bet does **not** live at audio→chords; it lives in the **representation layer** on top (cycle / section / chart construction). So "competitors use AI for audio→chords" is *not*, by itself, evidence we need learned Song Intelligence. There are two different ceilings:

- **Ceiling A — the observer.** Errors trace to *wrong chord labels from the pre-trained model*, and persist when you swap observers. **This is the cheap ceiling** — the `ChordObserver` interface is already pluggable (see `observer-alignment-2026-05-28.md`); you license/swap a newer learned chord model, no rig, no corpus, no architecture change. A competitor's better front end almost always lands here. Only if *no available pre-trained model* suffices *and* fine-tuning your own is required does it become the big move — and that is gated on the labeled corpus.
- **Ceiling B — the representation layer.** This is the real question, and it has distinct, observable signals:

  1. **Heuristic saturation + whack-a-mole.** Marginal corpus-score gain per heuristic added asymptotes toward zero *while* regressions-per-fix rises above ~1 (fixing song X reliably breaks song Y). The classic sign of overfitting hand-rules to a corpus. **Measure this explicitly** — it is implicit in the phase structure already.
  2. **Residual errors are *semantic*, not *parametric*.** The remaining failures are no longer "tune TAU/threshold" failures; they require context a local rule cannot see — global, relational, or gestalt judgment ("this is a chorus by how it relates to the whole song"; "these two sections are the *same* despite different surface chords"). Relational/global structure is exactly what learned representations exist to capture and rules cannot.
  3. **Humans agree; rules can't reproduce it. (The primary instrument.)** If musicians show *high inter-rater agreement* on the right answer but no deterministic rule reproduces their judgment, you have a *learnable function you cannot hand-specify* — the textbook trigger to train. Conversely, if *humans* disagree, it is genuine ambiguity, not a ceiling — do **not** train on noise. This is the sharpest falsifiable test, and it is built directly from the corpus + second-reviewer work.
  4. **Transferability/similarity tasks arrive.** The moment the roadmap demands cross-song reasoning — difficulty spaces, "songs like this one," transfer — the ceiling is structurally near: those are *embedding-shaped* problems, not rule-shaped, and hand-built features plateau on them by nature.
  5. **A competitor quality gap that *survives attribution*.** A gap that remains after you've matched their chord model (Ceiling A) and their data/UX — i.e., attributable specifically to learned representation, not to a licensable observer or a bigger song catalog.

**The ramp, not the cliff.** Crossing Ceiling B is *graduated*, which de-risks both compute and explainability: frozen heuristics → heuristics computed on *learned features* (e.g. embeddings from a pretrained audio model or the observer's internal representations) → light learned models on those features → fully learned representation. You blend learned features into the existing pipeline and measure, rather than betting the system on a from-scratch model.

**The instrument to build now — and it's the corpus.** Every signal above is measured *against ground truth*; signal 3 specifically requires inter-rater data. So the labeled corpus is not only future training fuel — **it is the sensor that tells us *when* to cross.** Build it (see `docs/strategy/ground-truth-strategy.md`), instrument marginal-gain-per-heuristic (signal 1) and a parametric-vs-semantic residual-error tag (signal 2, an extension of `docs/failure-taxonomy.md`), and the ceiling becomes *observable on arrival* instead of discovered late. The corpus is both the trigger sensor and the fuel — which is the strongest single argument for investing in it now.

## Status

Decision of record as of 2026-06-09 (red-teamed 2026-06-10). Status: **recommended-pending-validation**. Action items, in order:
1. **Validate first, cheaply, before buying:** spin up a cloud Linux GPU instance for an hour or two, reproduce the devcontainer, run the harness, and characterize the output diff vs. the macOS baseline (numerical drift → re-baseline; bug → investigate). Retires the largest technical risk pre-purchase. Claude can drive this.
2. **Then buy the Balanced-tier single-GPU Ubuntu desktop + a current portable.** Time it to land just before the intern ramps. Set it up as a shared compute + **data** host (Tailscale, non-sudo intern account, 3-2-1 backup of audio + corpus) with the **environment defined in a devcontainer**, not tied to the box.
3. **ML training rig (cluster)** — deferred, no action.
4. **Provider-agnostic LLM interface; decision layer kept auditable/evaluable** — design constraints to honor when the upper layers are built, not tasks now.
5. **Watch (not now):** learned Song Intelligence (§3 red-team 2) and the MLOps/operational-complexity curve (§5) — data and operational maturity are the binding future constraints, not compute.

_Related: `docs/strategy/ground-truth-strategy.md` (the labeled corpus — "data is the binding constraint" made concrete) and `docs/regression-corpus.md` (the current benchmark inventory)._
