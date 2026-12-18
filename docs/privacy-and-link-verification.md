# Privacy, Link Integrity & Asset Verification Architecture

This document summarizes the automated pre-release verification gates used to maintain [thedollfiles.com](https://thedollfiles.com) and its multi-platform short-form film pipeline.

## 1. Binary-Aware Privacy Scanner (v3.47 Architecture)

Early static-site scanners attempted to decode all files as UTF-8 text, which caused false skips or errors on `.mp4`, `.webp`, and audio assets. On December 6, 2026, the backup and release privacy scanner was upgraded to handle media binaries natively:

1. **Text assets (`.html`, `.css`, `.js`, `.md`, `.xml`, `.json`):** Regex scan against a runtime-loaded redaction list (personal identifiers, private paths, emails, account IDs, tokens, and style prohibitions).
2. **Video and audio binaries (`.mp4`, `.wav`, `.mp3`, `.m4a`):**
   - Extract container and stream metadata via `ffprobe -show_format -show_streams -of json` (checking `encoder`, `comment`, `artist`, `title`, and creation-host tags).
   - Run printable-string extraction (`strings -n 6`) piped through the same privacy pattern set so embedded paths or authoring metadata cannot slip through.
3. **Positive-control check:** Every scrub run verifies that its regexes still fire against known private test strings before reporting `0 hits` on the public staging tree.

## 2. Live URL & Snapshot Integrity Verification

- Before promoting a site snapshot (e.g., v3.47: 152 files, 225 live URLs), every internal route and asset link is checked for HTTP 200 status.
- Rollback snapshots (e.g., v3.46) and current releases are stored as SHA-256 checksummed archives.
- Production deploys remain gated behind explicit owner approval in the dedicated Web Architect workflow.

## 3. Multi-Platform Audiovisual QC Gate

Before any short-form film is scheduled or swapped across Instagram Reels, TikTok, and YouTube Shorts:

1. **Archive original read-only** and record its SHA-256 hash.
2. **Automated stream check:** Verify video/audio durations match (`ffprobe`), check for unexpected silence gaps (`silencedetect`), and measure integrated loudness (EBU R128 LUFS).
3. **Full watch-with-sound review:** Confirm soundtrack continuity, readable timed text, footage quality, cover frame, caption accuracy, and closing brand card.
4. **Safe platform replacement:** Upload and natively confirm the repaired booking (recording platform ID, scheduled timestamp, and copyright-check status) **before** removing any superseded slot.
