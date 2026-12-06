# Video packages

The standard (set Dec 2, 2026): silent, faceless, prerecorded essays built on my argument. Captions and on-screen documents carry the evidence. My own recorded voice is optional. AI voice, TTS and voice-changing are banned, and so are realistic AI images or video of real people.

## Folder layout (real example: the Thiel essay release)

```
release/
  README.md              which version to use, what's superseded
  RELEASE-BLOCKERS.md    what still stops release
  shared/
    v2/                  build script, timeline JSON, phone-size checks, OCR fidelity checks
  youtube/
    video/  thumbnail/  title/  description/  captions/  sources/  disclosure/
  rumble/
    same folders + STAGED.md (license choices left to the owner)
```

## Checks every package runs

- Caption speed: max 17 characters per second, max 42 characters per line. The build refuses cards over the limit.
- Phone legibility: frames pulled at 390 px wide and OCR'd to confirm captions still read on a phone (see `../examples/phone_check.py`).
- Sources sheet: every on-screen line in a table against its source (see `../examples/sources-sheet-sample.md`).
- Platform disclosure: YouTube's altered or synthetic content question is answered per video. Rumble license terms are summarized for me to choose, never chosen for me.
- Old versions are kept beside new ones and clearly labeled superseded.

## Status (Dec 5, 2026)

Six packages exist locally (Dear Milei, Turbines, Caputo, Thiel, and two on HOLD). None of those six is public yet. Three other videos are public on YouTube and three are embedded on the site. Records credit those to another agent or leave them unattributed (see DELIVERABLES.md).
