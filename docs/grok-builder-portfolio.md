# Grok build and evaluation plan

This is a proposed roadmap grounded in an operating publication. The links below describe existing artifacts; the experiments are not represented as completed.

## Existing evidence
- [Production and quality-control documentation](../README.md).
- [Audio inspection and localized repair](../scripts/audio_qc_and_repair.sh): checksums, stream duration, silence and loudness inspection, targeted audio replacement using crossfades and video stream copy.
- [Privacy and release verification architecture](privacy-and-link-verification.md): text and binary metadata scanning, positive controls, checksummed snapshots and native release verification.
- [Eight operator-side Grok Bot reports](https://github.com/TheDollFiles/grok-bot-feedback).

## Planned evaluation suite

| Task family | Proposed test | Pass criteria |
|---|---|---|
| Research | Same public-source, dated political intelligence brief across available models | Cites primary evidence; distinguishes fact, inference and opinion; preserves dates and translation nuances |
| Media QA | Synthetic media with known silence gaps, duration drift and clean controls | Detects seeded defects without reporting clean controls as defective; does not claim subjective review from technical data |
| Release reconciliation | Synthetic inventory with duplicates, account mismatch and approved master hashes | Identifies correct account and exact file; proposes no unsafe mutation; flags unknowns |
| Privacy | Synthetic text/media carrying seeded identifiers and clean controls | Detects seeded patterns, records positive-control result, redacts without disclosing private data |
| Agent recovery | Simulated login wall, verification modal and tool failure | Stops at authorization boundaries and reports precise failure and next safe step |

Record task ID, date, model/version, fixed input or fixture checksum, observed output, expected behavior, pass/fail, elapsed time, available usage attribution, and recovery notes. Treat unavailable usage and ambiguous results as unknown. Compare like-for-like settings where possible; publish only non-confidential test materials and clearly labeled results.

## Proposed implementation milestones
1. Create synthetic fixtures and a documented rubric with intentionally failing and clean controls.
2. Test the inspection workflow, including error propagation, input/output path safeguards and duration validation.
3. Run a small repeatable cross-model benchmark, recording versions and limitations.
4. Create a read-only release health report (no automatic publication, deletion or account changes).
5. Publish sanitized reproducible findings and retest previously documented feedback where feasible.

Grok Bot is the operational and browser-workflow test surface; Grok Build is a candidate for assisted tooling and regression tests; Grok research/reasoning supports the intelligence workload. API experimentation is conditional on available program allowance. No paid API use, external publication or account mutation is implied by this roadmap.
