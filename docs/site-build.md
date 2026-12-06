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

Newest first. Each Article is added the same day it goes live on X, with the exact title, cover, date and published text. No em dashes. Bylines credit the brand.
