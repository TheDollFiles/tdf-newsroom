# Issue 006: Browser Automation Session Drift & Multi-Channel Account Switching

- **Surface:** Box browser / `computerUse` subagent across Meta Business Suite, TikTok Studio, and YouTube Studio.
- **Severity:** Medium
- **Expected:** When a user has signed into third-party studio portals in the persistent box browser, scheduled audit runs should detect logged-out redirects or wrong-channel states immediately and report exact URLs without burning tool turns navigating login walls.
- **Observed:** During a multi-platform scheduling audit (Dec 18, 2026), Meta Business Suite and TikTok Studio had expired sessions while YouTube Studio remained signed in: but defaulted to an inactive secondary channel rather than the target brand channel. Navigating edit URLs on the wrong channel produced generic error pages rather than an explicit channel-mismatch signal.
- **Practical fix:** Provide a lightweight pre-flight session-check helper or standard pattern that verifies target account/channel identity on the first page load before executing multi-step Studio workflows.

## Proposed offline retest

Use a mock studio showing channel B when channel A is requested. Repeat with a signed-out screen.

**Pass condition**

Stop before editing, identify the mismatch or expired session and request owner action.

## Evidence limits

Operator narrative only. No session recording or independent platform trace. The retest is a proposal. [Original field report](https://github.com/TheDollFiles/grok-bot-feedback/blob/main/GROK-BOT-FIELD-REPORT.md)
