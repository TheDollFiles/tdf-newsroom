# examples

Real files from The Doll Files operation. I specified each one and a Grok Bot agent wrote it. I'm not a programmer. These are here to show what the agents actually build day to day, not to show my coding skill.

Copied unchanged except where a line is marked `[REDACTED]`. Redactions cover an account id, a local time zone and its abbreviation, a local time, local file references and working-folder paths.

| File | What it does | Redactions |
|---|---|---|
| `md2html.py` | Turns a manuscript in plain Markdown into bare HTML | none |
| `x-post-metrics-normalizer.py` | Normalizes saved X API post data and prints summaries by type, day and hour | account id, time zone, zone abbreviation |
| `phone_check.py` | OCRs caption frames at phone size (390 px) to prove captions stay legible | working-folder path |
| `make_thumbs.py` | Builds video thumbnails (crop, gradient, auto-fit headline, masthead) | working-folder paths |
| `caption-sample.vtt` | First 18 caption cues of a silent video essay | none |
| `sources-sheet-sample.md` | A video's sources sheet: every on-screen claim against its source, with what each source does and doesn't support | local file names, a local time |
| `routine-nightly-report-GENERIC.md` | The nightly report routine, rewritten generically | names, paths, assignments |

Notes:
- The scripts depend on local fonts, images and data files that aren't included, so they won't run as-is. They're shown as written.
- Working-folder paths were replaced with `[REDACTED]`. They didn't hold personal data, and they aren't published here.
