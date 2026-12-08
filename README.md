# The Doll Files newsroom

I run the editorial desk. Specialized Grok Bots help turn an original argument into a sourced article, a static-site build and a film package. ChatGPT Work shares rendering duties and maintains operational records. I approve each public edition.

Start with [the Jensen II release](docs/jensen-release.md), then follow an edition through the [operating architecture](docs/architecture.md). The [working examples](examples/) identify the founder as specifier and Grok Bot as code author.

## What's here

| File | What it covers |
|---|---|
| [docs/publishing-pipeline.md](docs/publishing-pipeline.md) | Historical X-first release sequence and its verification checks |
| [docs/verification-rules.md](docs/verification-rules.md) | VERIFIED / UNVERIFIED labels and what happens when a check fails |
| [docs/routines.md](docs/routines.md) | The recurring reports: nightly newsroom report, morning brief, daily video brief |
| [docs/video-packages.md](docs/video-packages.md) | How a silent, faceless video essay gets packaged for release |
| [docs/site-build.md](docs/site-build.md) | How the static site is built, checked and deployed |
| [docs/agents-and-approvals.md](docs/agents-and-approvals.md) | Who does what, and what always needs my approval |
| [docs/how-tdf-runs-on-agents.md](docs/how-tdf-runs-on-agents.md) | A public explainer of the same split, in my voice |
| [DELIVERABLES.md](DELIVERABLES.md) | Every published File, newest first, from the live sitemap |
| [examples/](examples/) | Scripts and files the agents wrote, copied as written except marked redactions |

## Dated operating snapshot

- 49 Files published on thedollfiles.com since Oct 16, 2026 (sitemap checked Dec 5, 2026: 64 URLs, 49 under /files/).
- 3 public videos on YouTube and 3 embedded on the site (checked Dec 5, 2026). View counts are in single and low double digits.
- 49 followers on X (public profile read, Dec 5, 2026).
- 0 confirmed newsletter subscribers at the last count (Nov 28, 2026).
- No revenue yet. Live Stripe account checked Dec 6, 2026: $0 balance, 0 charges, 0 payment intents, and one expired unpaid $149 checkout.

What this repo shows is the operation's output and how carefully it's checked. It doesn't claim reach.

## Rules that never bend

1. Nothing public without my explicit approval: no posts, uploads, deploys, emails or spending.
2. Every factual, legal, court, quote or number claim gets checked before it ships. A claim that fails the check gets flagged. It never gets swapped for an invented "correction".
3. Pseudonymous: no legal name, face, voice clone or location. AI voice and TTS are banned, and so are realistic AI images or video of real people.
4. Each agent keeps its own lane, and records say which agent made what.

All examples are sanitized. Credentials, personal details and private correspondence are removed. The code in `examples/` was specified by me and written by a Grok Bot agent. I'm not a programmer.

Licensed under MIT, copyright The Doll Files.
