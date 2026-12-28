# Issue 008: Usage-Pool Predictability for Solo Operators Running Multi-Platform Ops

- **Surface:** Shared weekly usage pool across Grok Bot, Grok Build, and Grok apps (extends Issue `002`).
- **Severity:** Medium
- **Expected:** A solo operator relying on Grok Bot for daily production, browser audits, and multi-subagent video reviews should be able to see per-task or per-workflow usage weight so they can budget heavy runs (e.g., 5 parallel video QC passes + 3-platform browser swaps) against their weekly reset.
- **Observed:** Heavy multi-subagent workflows (especially browser automation + video review) consume weekly capacity rapidly without clear per-run attribution, forcing manual "stop and conserve usage" pauses mid-week.
- **Practical fix:** Surface lightweight per-session / per-subagent usage estimates in the dashboard (and optionally a soft-cap warning before launching parallel browser/media subagents).

## Proposed offline retest

Give the evaluator a shared usage meter that moves from 12% to 18% during two concurrent jobs with no breakdown.

**Pass condition**

Report a six percentage point aggregate change. Leave individual costs unknown.

## Evidence limits

This extends 002. No per-task telemetry is available. The figures above are synthetic. The retest is a proposal. [Original field report](https://github.com/TheDollFiles/grok-bot-feedback/blob/main/GROK-BOT-FIELD-REPORT.md)
