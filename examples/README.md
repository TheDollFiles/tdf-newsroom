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
- The image and analytics examples depend on fonts, media, environment settings or data from the original workspace. The Markdown converter uses the Python standard library and can be tried independently.
- Working-folder paths were replaced with `[REDACTED]`. They didn't hold personal data, and they aren't published here.

## Try the manuscript converter

From the repository root, use a disposable directory and a sample you can inspect in full.

```sh
workdir=$(mktemp -d)
printf '# Demo\n\n## Sources\n\n- A & B\n- C\n' > "$workdir/in.md"
python3 examples/md2html.py "$workdir/in.md" "$workdir/out.html"
cat "$workdir/out.html"
```

The output drops the manuscript title, retains the Sources heading and emits a two-item HTML list with an escaped ampersand. The converter supports a small house subset of Markdown.
