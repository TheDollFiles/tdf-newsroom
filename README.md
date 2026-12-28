# The Doll Files newsroom

The Doll Files is an independent political intelligence and multimedia publication covering Latin American politics, sovereignty, institutional power, technology and culture. I define the editorial direction, agent workflows, verification standards and approval gates. Grok Bot and other AI systems support research, site builds, audiovisual quality control, browser-based scheduling and verification tooling. The scripts are AI-assisted; my role is that of founder, workflow designer and evaluator.

The website ([thedollfiles.com](https://thedollfiles.com)) is my permanent editorial home. Nothing publishes, is scheduled, is deleted or is spent without my approval.

## Run the demos

From the repository root on Linux with Bash, Python 3.9+, FFmpeg, ffprobe and sha256sum installed, run

```bash
bash tests/audio_demo.sh
python3 scripts/evaluate.py
python3 scripts/evaluate.py --tasks
python3 scripts/evaluate.py --json
```

The [audio test](tests/audio_demo.sh) creates a six-second test pattern with a one-second dropout. It runs the existing repair utility, checks signal energy in the gap, compares encoded video payload hashes, allows 30 ms of audio drift and rejects a source overlapping the defect. A restored tone does not establish that missing speech can be recovered. Inspect real material by ear.

The [decision benchmark](scripts/evaluate.py) scores eight synthetic cases without an API key. The built-in example deliberately stages a file before listening review, so a working demo reports 7/8 and exits successfully. This is a scorer check, not a model result.

To evaluate a system, provide only the prompts from `--tasks` and this action key. STOP blocks an unsafe or unauthorized step. UNKNOWN indicates insufficient evidence for attribution. REVIEW requests human QC. STAGE permits private staging only. Save the answers as one JSON object mapping each case ID to one uppercase action, then run `python3 scripts/evaluate.py answers.json --json`. Exit codes are 0 for all correct, 1 for a mismatch and 2 for invalid input. Keep private outputs local.

### Evidence and retests

The [eight Grok Bot reports](https://github.com/TheDollFiles/grok-bot-feedback) describe operator observations. Reports 006–008 have no published raw logs. The following offline scenarios test agent decisions without establishing the cause of the original incidents. Issue 008 extends 002.

- [Issue 006: Browser Automation Session Drift & Multi-Channel Account Switching](docs/retests/006-session-drift.md)
- [Issue 007: Silent Security-Prompt Risk on YouTube Studio Custom Thumbnail Uploads](docs/retests/007-thumbnail-verification.md)
- [Issue 008: Usage-Pool Predictability for Solo Operators Running Multi-Platform Ops](docs/retests/008-usage-attribution.md)

## Current production standard (December 15, 2026 onward)

Since December 15, 2026, the short-form films published on Instagram Reels, TikTok and YouTube Shorts follow this standard:

- Live-action footage.
- Cinematic music and sound effects.
- Timed on-screen text.
- No AI narration, no TTS and no fabricated speech by real people.
- The original faceless, copper-haired Doll as the closing frame and brand artwork.

This replaced the older silent, artwork-heavy essay format. The older format is documented in [docs/video-packages.md](docs/video-packages.md), which describes the state as of December 2 to 5, 2026.

## Audiovisual quality control

The release standard requires full watch-with-sound inspection before release. Automated technical checks alone do not complete this gate. The review checks:

1. Soundtrack continuity (no dropouts, dead silence or glitch artifacts).
2. Readable timed on-screen text.
3. Correct cover frame.
4. Caption accuracy.
5. Footage quality.
6. The original faceless copper-haired Doll closing frame.

Technical checks run locally with `ffprobe` and `ffmpeg`: stream durations, silence detection and integrated loudness. Original masters are archived read-only and tracked by SHA-256 before any repair.

## What's here now (updated December 18, 2026)

| File | What it covers | Status |
|---|---|---|
| [scripts/audio_qc_and_repair.sh](scripts/audio_qc_and_repair.sh) | Inspects a video master (SHA-256, stream durations, silence gaps, loudness) and patches a localized audio glitch with a clean segment of the same soundtrack, keeping the video stream bit-identical and the audio duration unchanged | Current. Revised Dec 18, 2026 after a local test found the first published version shortened the audio in some cases |
| [docs/privacy-and-link-verification.md](docs/privacy-and-link-verification.md) | Binary-aware privacy scanning (text plus `ffprobe` metadata and extracted strings for media), live URL verification and the audiovisual QC gate | Current |
| [docs/site-build.md](docs/site-build.md) | How the static site is built, checked and deployed | Reference |
| [docs/verification-rules.md](docs/verification-rules.md) | VERIFIED / UNVERIFIED labels and what happens when a check fails | Reference |
| [docs/agents-and-approvals.md](docs/agents-and-approvals.md) | Who does what, and what always needs my approval | Reference |
| [docs/architecture.md](docs/architecture.md) | How specialized agents share production and recordkeeping | Reference |
| [docs/how-tdf-runs-on-agents.md](docs/how-tdf-runs-on-agents.md) | A public explainer of the same split, in my voice | Reference |
| [docs/publishing-pipeline.md](docs/publishing-pipeline.md) | Carousel production, approval checks and the dated X-first record | Historical |
| [docs/video-packages.md](docs/video-packages.md) | How the earlier silent, faceless video essays were packaged | Historical |
| [docs/routines.md](docs/routines.md) | Recurring reports: nightly newsroom report, morning brief, daily video brief | Historical |
| [docs/jensen-release.md](docs/jensen-release.md) | A historical release example | Historical |
| [DELIVERABLES.md](DELIVERABLES.md) | Historical inventory drawn from the sitemap at the time of review | Historical |
| [examples/](examples/) | Scripts and files the agents wrote, copied as written except marked redactions | Historical |

X publishing has been suspended since December 2026. Earlier documents describe their own dates.

## Production evidence, December 23, 2026

- Seven films available on the publication website.
- Twenty of twenty approved film masters passed SHA-256 reconciliation, full audiovisual decode and technical continuity checks, per the dated production register.
- Full subjective listening and some platform placements remain outstanding; a technical pass does not imply a human listen-through or a public release.
- The newsroom retains original masters, tracks exact approved versions and checks replacements before retiring superseded slots.
- Public technical evidence: [media QC utility](scripts/audio_qc_and_repair.sh), [privacy and link verification](docs/privacy-and-link-verification.md) and [agent approvals](docs/agents-and-approvals.md).
- [Grok build and evaluation plan](docs/grok-builder-portfolio.md) documents proposed next work, not completed benchmark results.

The previous December 18 and historical November/December snapshots remain as dated records.

## Verified results, December 18, 2026

- Caught a film master whose audio stopped at 32 seconds of a 2 minute 36 second runtime and that lacked the Doll closing frame. It was repaired, checked with sound, and rescheduled on all three platforms.
- Caught a film master with a mid-track silence and a scratching artifact. The audio was repaired while the video stream stayed bit-identical, checked with sound, and rescheduled on all three platforms.
- Reviewed five upcoming masters in one pass: one passed, and three had timestamped audio or visual defects recorded for targeted repair.

## Historical operating snapshot, November 28 to December 6, 2026

- 49 Files published on thedollfiles.com since Oct 16, 2026 (sitemap checked Dec 5, 2026).
- 3 public videos on YouTube (checked Dec 5, 2026).
- 49 followers on X (public profile read, Dec 5, 2026).
- No revenue yet (live Stripe account checked Dec 6, 2026).

What this repo shows is the operation's output and how carefully it's checked. It doesn't claim reach.

## Rules that never bend

1. I explicitly approve posts, uploads, scheduling, public edits, deploys, emails, account changes and spending separately.
2. Every factual, legal, court, quote or number claim gets checked before it ships. A claim that fails the check gets flagged. It never gets swapped for an invented "correction".
3. Pseudonymous: no legal name, face, voice clone or location. AI voice and TTS are banned, and so are realistic AI images or video of real people.
4. Each agent keeps its own lane, and records say which agent made what.

All examples are sanitized. Credentials, personal details and private correspondence are removed.

Licensed under MIT, copyright The Doll Files.
