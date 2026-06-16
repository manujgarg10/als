# ALS Phase 0 Charter

This is the founding document for Asset Liquidation Scout. It defines what ALS is, what "done" means, what ALS deliberately is not, and the operating system ALS begins with. It is written to reflect the central lesson of the AIMC operating-system audit: **earn complexity through evidence.** AIMC's audit found that its primary risk was over-investment in process; ALS therefore begins intentionally lean and grows only on triggers recorded in the governance model below.

## Founding operating decisions (ALS's initial operating system)

These are the decisions made *before the first line of code*. Together they are ALS's operating system; everything else is deferred until a trigger fires.

1. **Freeze the spec before looking.** Define "good enough for AIMC" as a concrete, written, frozen specification before browsing any listing — derived from AIMC's settled compute strategy (single-GPU Ubuntu desktop for inference and dev; no training rig). This is ground-truth-before-the-run, and it is the keystone decision.
2. **Set a budget ceiling and a written "good deal" bar before browsing.** A candidate is judged against a pre-committed bar (price band, condition, must-haves vs. nice-to-haves), never against a bar rationalized after falling for a listing.
3. **Set a decision deadline and a kill/widen trigger.** If no qualifying deal appears by the deadline, a pre-decided action fires (widen search radius, raise budget, or buy new) — so search fatigue resolves into a decision instead of a bad purchase.
4. **Start manual; do not build tooling until manual scanning is proven too tedious.** The default is a saved search plus marketplace alerts. A scraper, aggregator, or scoring script is earned, not assumed (see governance triggers).
5. **Keep one running decisions log.** A single append-only log of real decisions (why this spec, why this budget, why a candidate was rejected) — the lightweight form of AIMC's decision records.
6. **Keep one candidate-evaluation table.** When listings appear, score them against the frozen spec and budget in one table — the single source of comparison truth.
7. **Use this repo's `CLAUDE.md` as durable AI context.** ALS will likely use Claude; a small persistent map means each session starts informed.
8. **Stay lean by default.** No phases, no deferral register, no regression harness, no review handoffs, no CI, no documentation policy — each omitted on purpose and re-entered only on a written trigger.

## Purpose

Acquire a good-value second-hand workstation capable of comfortably running AIMC's compute workload for development and inference, at or below a defined budget, within a defined time horizon — or reach a confident, evidence-backed decision to buy new, widen the search, or abandon.

## Problem statement

Manually monitoring second-hand marketplaces for a workstation is tedious and error-prone, and without a pre-committed spec and "good deal" definition it is easy to overpay, to buy more machine than AIMC needs, or to settle for a poor deal out of search fatigue. The hard part is not finding listings; it is judging them against a fixed bar and deciding in bounded time.

## Success criteria

ALS succeeds when **either** a workstation meeting the frozen spec is purchased at or below the budget ceiling within the time horizon, **or** a deliberate, recorded decision is made to buy new / widen / abandon because no qualifying deal appeared. A purchase that the evaluation table and decisions log show was judged against the pre-committed bar is a success even if it is not the theoretical cheapest; an impulse purchase that beat the bar only in hindsight is not.

## Non-goals

ALS is not an ML training rig (AIMC has decided against local training hardware). It is not a general price-tracking platform, a resale or arbitrage tool, or a multi-category scout — it targets the one workstation AIMC needs. It is not a long-lived product, and it is not a place to practice AIMC's heavyweight engineering process.

## Major risks

The dominant risk is **search fatigue leading to a rationalized bad deal** — mitigated by decisions 2 and 3 (pre-committed bar, kill/widen trigger). Second is **spec creep / over-buying** — buying training-grade hardware AIMC has explicitly decided it does not need; mitigated by freezing the spec from AIMC's compute strategy. Third, and most relevant to this charter, is **the meta-risk of ALS over-engineering itself** — building a scraper or a scoring system whose effort exceeds the saving on a single purchase; mitigated by the start-manual default and the earn-complexity rule. Lesser risks: marketplace scams (mitigated by condition/verification checks in the evaluation table) and price volatility (mitigated by the budget band and deadline).

## Phase 0 scope

Phase 0 is documentation and decision only — no implementation. Its deliverables are this charter (including the founding decisions and governance model), the operating-principles classification, and the portability study. Phase 0 closes when the spec, budget, "good deal" bar, sources, deadline, and triggers are all written down and frozen.

## Evidence required before substantial implementation

No tooling is built until all of the following exist, because each is the evidence that justifies the next step:
- a **frozen spec** confirmed against AIMC's `compute-and-ml-strategy` decision (CPU, RAM, GPU/VRAM, storage, OS compatibility) — draft starting point to confirm: a multi-core CPU sufficient for madmom inference, a single modern GPU with enough VRAM for demucs, ≥32 GB RAM, SSD, Ubuntu-compatible — **these numbers are placeholders until confirmed against AIMC's compute strategy and must not be frozen on guess**;
- a **budget ceiling and "good deal" bar** in writing;
- a **source list** (which marketplaces, which search terms, which radius);
- and critically, **evidence that manual scanning is insufficient** before any scraper is built — i.e. you have actually run the saved searches and found the volume or cadence genuinely too high to track by hand. Until that evidence exists, manual monitoring plus alerts is the implementation.

## Governance model

ALS's governance is deliberately minimal and forward-looking: it says what exists now, what is deferred, and what trigger promotes a deferred item.

**Exists on day one:** the frozen spec and "good deal" bar (ground-truth); the budget and deadline with a kill/widen trigger; one decisions log; one evaluation table (when listings appear); `CLAUDE.md` as AI context; a git repo with docs committed. That is the whole operating system.

**Deferred (not built until triggered):** any code or tooling; a candidate-scoring function and the couple of unit tests that would guard it; CI; phases; a deferral register; review handoffs; a documentation policy.

**Triggers that should cause ALS to adopt more structure:**
- *Manual scanning proves too tedious or high-volume* → build a saved-search aggregator or a light scraper, and add a small unit test for any scoring logic it contains (the simplified standing-oracle principle).
- *ALS outlives the single purchase* (it becomes a recurring asset-scouting habit) → reconsider lightweight phases or a real backlog; until then, a single arc with a checklist suffices.
- *More than one person collaborates on ALS* → formalize decision ownership and consider third-party tracking; at solo scale, markdown-in-repo is superior.
- *ALS's own docs or code start causing confusion* → adopt the documentation-pruning rule (AIMC's OS-3 lesson) before adding more docs.

If none of these fire, ALS should remain exactly this size until the workstation is bought.
