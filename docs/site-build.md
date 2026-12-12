# Site build

thedollfiles.com is a static site built by a separate agent, TDF Web Architect.

## How it works (from the site's own pipeline docs)

1. **Source of truth:** the last approved package. A new version is that package plus an overlay folder of files to add or replace. Approved editorial files the overlay doesn't list stay byte-identical.
2. **Build:** the builder writes a zip only if the checks pass, and it refuses preview builds and placeholder payment links.
3. **Checks:** integrity, HTML, links, feeds, brand rules, a structure diff against the approved version, mobile screenshots at 390 and 1280 px, and a privacy scan that matches salted hashes of protected identifiers and never prints them.
4. **Backup:** the approved zip is stored immutably with SHA256 sums.
5. **Approval:** I approve the specific version and its zip hash.
6. **Deploy:** an upload to the hosting provider. The custom domain is never changed.
7. **Post-deploy:** a live check. Only on a pass does the new version become "approved".

Exit codes: 0 pass, 2 check failure, 3 privacy failure, 4 infrastructure unavailable.

## Site rules

Follow the [publishing pipeline](publishing-pipeline.md). Since December 9, 2026, the website has its own release decision. The former same-day X mirror rule survives in the historical record only.

Use the approved site title, cover, date and text. Keep public listings newest first. Check that hidden essays stay out of public routes, indexes, feeds and sitemaps. No em dashes. Bylines credit the brand.

I authorize deployment of the exact version and zip hash in the Web Architect’s own chat. Record the build as the new approved baseline only after the live check passes.
