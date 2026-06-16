# ALS Operating Principles

This is the lean set of operating principles ALS actually runs on, derived by classifying each of AIMC's operating principles as **import unchanged**, **import simplified**, or **omit**. It states the resulting ALS principles plainly so a reader needs only this document to know how ALS works; the per-principle rationale and the reasoning for why ALS diverges from AIMC are in `als-portability-study.md`. Source material: AIMC's `docs/operating-system/aimc-operating-principles.md`.

The goal is not to reproduce AIMC. It is to give ALS the minimum operating system required to succeed. Where AIMC offers a lightweight and a heavyweight version of a principle, ALS takes the lightweight one or less.

## Imported unchanged

**Ground-truth before the run.** Define the correct answer before you measure. For ALS this is the keystone: write and freeze the spec and the "good deal" bar *before* browsing listings, and never tune the bar to a listing you have grown attached to. This is exactly the discipline that protects a second-hand purchase from the search-fatigue trap, and it costs nothing.

**Persistent context for AI collaborators.** A single `CLAUDE.md` at the repo root gives each AI session a durable map — what ALS is, the frozen spec, the conventions, and the earn-complexity rule. ALS takes the lightweight form (one file), not the heavyweight stack of memory files, handoffs, and skills.

## Imported simplified

**Trigger-gated deferral.** ALS keeps the discipline of writing down what is deferred and what would change the decision — but as a short triggers list inside the charter's governance model, not a classified register. The most load-bearing instance is the kill/widen trigger: if no qualifying deal appears by the deadline, a pre-decided action fires.

**Decision records.** ALS keeps one running, append-only decisions log (why this spec, why this budget, why a candidate was rejected) — the lightweight form of AIMC's decision records, without a structured ADR folder or an index.

**A standing oracle, proven red-first.** ALS has no correctness oracle to maintain and no corpus. This principle is imported only conditionally: *if* a candidate-scoring script is ever written, a couple of unit tests on it (proven to fail before they pass) are warranted — and not before. Until tooling exists, the "oracle" is the frozen "good deal" bar applied by hand.

## Omitted

**Process-as-code (skills).** ALS has no procedure repeated often enough to justify encoding. Omit.

**Executor→reviewer AI handoff.** ALS has no high-stakes architecture; a buying decision is reviewed by reading the evaluation table, not by a review-handoff ceremony. Omit.

**Documentation boundary test and anti-drift enforcement.** ALS's documentation will never reach the volume at which drift is a real problem; adopting an approved-file-list and a pre-commit hook now would be pure ceremony. Omit (with a governance trigger to revisit only if ALS's own docs start causing confusion).

**Phase structure with synthesis and gate reviews.** ALS is one short arc, not a multi-phase program; a simple checklist replaces phases, and deep sub-step numbering is explicitly the kind of smell to avoid. Omit.

**Explicit version axes.** ALS has no schema, algorithm, or dataset that evolves independently and needs migration discipline. Omit.

**AIMC-specific domain artifacts** (the observer trap, the 0.72 gate, pipeline version constants, the corpus schema, the DC contents) are not principles and are not ported by definition.
