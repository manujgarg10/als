# Claude Code Instructions — ALS

## What this is

Asset Liquidation Scout (ALS) is a small, time-boxed purchasing-decision project: find and buy a good-value second-hand workstation good enough to run the AI Music Copilot (AIMC) compute workload (madmom chord inference, demucs source separation, local dev). It is explicitly **not** an ML training rig — AIMC's settled compute strategy is a single-GPU Ubuntu desktop for inference and dev, no training hardware. ALS ends when the machine is bought, or when a confident decision to buy new / widen / abandon is reached.

Start every session at `docs/phase-0-charter.md`. The charter's founding-decisions section is the operating system; do not exceed it without a trigger.

## The one rule that overrides defaults

**Earn complexity through evidence.** ALS was deliberately seeded lighter than its parent project AIMC, whose own operating-system audit found that over-investment in process was its main risk. Do not import AIMC machinery (phases, a deferral register, regression harnesses, review handoffs, CI, documentation policies) into ALS on instinct. Each is omitted on purpose and re-enters only when a written trigger in the charter's governance model fires. When in doubt, do less.

## Conventions

- **No code until the spec and the "good deal" definition are frozen** (ground-truth before the run). Define the bar before looking at listings, never tune the bar to a listing you like.
- **Start manual.** Do not build tooling (a scraper, an aggregator, a scoring script) until manual scanning is proven too tedious — that is a charter trigger, not a default.
- Keep the operating artifacts to: this `CLAUDE.md`, the charter, the operating-principles and portability-study docs, a running decisions log (created when search-phase decisions begin), and one candidate-evaluation table (created when listings appear). Nothing more until earned.
- **Docs:** write Markdown as flowing prose — one line per paragraph, no hard wrapping. Lists and tables are fine.
- **Commits:** conventional prefixes (`docs:`, `feat:`, `chore:`); end messages with the Co-Authored-By trailer.

## Key references

- Project + operating system: `docs/phase-0-charter.md`
- ALS's lean operating principles: `docs/operating-principles.md`
- Why ALS differs from AIMC: `docs/als-portability-study.md`
- Source material (parent project): AIMC's `docs/operating-system/` — principles, audit, improvement roadmap.
