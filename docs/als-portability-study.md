# ALS Portability Study

This is the durable record of how ALS was bootstrapped from AIMC's operating system: what was imported, what was simplified, what was rejected, and why. Its purpose is to let a future reader understand *why ALS was structured differently from AIMC* rather than having to reconstruct that reasoning. It was first produced as a conversational analysis (AIMC operating review, Deliverable 3) and is persisted here as a first-class artifact. Source material: AIMC's `docs/operating-system/` (the operating principles, the 2026-06 audit, and the improvement roadmap).

## The framing that drives every decision below

ALS is a short-lived, bounded, decision-support project — find and buy one workstation, then stop. AIMC is a long-horizon, research-heavy software project whose output is partly the reasoning itself. The single most important input to this study is AIMC's own audit conclusion: **AIMC's primary operating risk is over-investment in process, not under-investment.** If that is true of the parent, then the dominant failure mode for a much smaller child project is cargo-culting the parent's machinery. So the default disposition here is to omit or simplify, and the burden of proof is on importing anything.

A useful asymmetry made the keystone decision easy: AIMC's most valuable and most portable principle — define success before you measure — is exactly what protects ALS from the classic used-hardware trap of rationalizing a mediocre deal out of search fatigue. The cheapest principle to port is also the most valuable one for ALS.

## Decision table

| AIMC principle / practice | ALS disposition | Rationale |
|---|---|---|
| Ground-truth before the run | **Import unchanged** | The keystone. Freeze the spec and "good deal" bar before browsing; it is free and it directly defuses ALS's dominant risk. |
| Persistent AI context (CLAUDE.md) | **Import unchanged (lightweight form)** | One `CLAUDE.md` pays off the first AI session; ALS skips the heavyweight memory/handoff/skills stack. |
| Trigger-gated deferral | **Import simplified** | Kept as a short triggers list in the charter, not a classified register. The kill/widen trigger is the load-bearing instance. |
| Decision records | **Import simplified** | One append-only decisions log, not an ADR folder. Cheap, and the rejection trail is genuinely useful when comparing finalists. |
| Standing oracle, red-first | **Import simplified → mostly latent** | No corpus, no harness. Reduces to a couple of unit tests *if and when* a scoring script is ever written; until then the frozen bar is applied by hand. |
| Process-as-code (skills) | **Reject** | No procedure is repeated often enough to encode. |
| Executor→reviewer handoff | **Reject** | No high-stakes architecture; a buying decision is reviewed by reading the evaluation table. |
| Documentation boundary test / anti-drift | **Reject** | Doc volume will never reach the level at which drift is real; the enforcement would be ceremony. (Governance trigger to revisit only if ALS docs cause confusion.) |
| Phase structure / synthesis / gate reviews | **Reject** (replace with a checklist) | One short arc, not a multi-phase program. |
| Explicit version axes | **Reject** | Nothing in ALS evolves independently enough to need migration discipline. |
| CI / automated gates | **Reject for now** | Disproportionate for a throwaway tool with little or no code. Re-enters only if meaningful tooling is built. |
| Third-party PM tooling | **Reject** | Same reasoning AIMC reached: markdown-in-repo is superior at solo scale. |

## What this means in practice

**Imported:** the two principles that cost almost nothing and pay immediately — define the bar before looking, and give the AI a durable map. **Simplified:** the three record-keeping disciplines (deferral triggers, decision log, conditional unit tests) shrink to their lightest useful forms. **Rejected:** everything whose value depends on scale, longevity, multi-person collaboration, a real codebase, or a domain oracle — none of which ALS has.

The net effect is that ALS begins with roughly five operating artifacts (a frozen spec/bar, a budget+deadline+trigger, a decisions log, an evaluation table, and a `CLAUDE.md`) against AIMC's phases, deferral register, regression harness, review handoffs, documentation policy, and CI. That gap is intentional and is the point of this document: ALS is not a smaller AIMC, it is a different *kind* of project, and its operating system was sized to the project rather than inherited from the parent.

## When the divergence should be revisited

This study reflects ALS as a single-purchase, solo, short-lived project. If any of the charter's governance triggers fire — manual scanning proves too tedious, ALS outlives the purchase, a second collaborator joins, or ALS's own docs start causing confusion — the corresponding rejected or simplified item should be reconsidered against the same earn-complexity standard, and this table updated. Absent those triggers, the lean shape stands.
