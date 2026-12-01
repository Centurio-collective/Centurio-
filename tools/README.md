# How the pages are made

The site has no build step: Netlify publishes the HTML at the repo root as it is.

- **Hand edited:** every page, except the two below. Edit the HTML directly.
- **Generated outside the repo:** `performance.html` and `progressive-capacity.html` were written
  by generator scripts kept in a Claude Code session, not in this repo. Each generator overwrites
  its page in full, so before regenerating either page, diff the generator's output against the
  page in this repo. Anything edited by hand since then would otherwise be lost.
- **Shared header:** after any header change, run `python3 tools/sync-header.py` (see the script).
- **Dashes:** run `node tools/check-dashes.mjs` before committing copy.

Generators for `1on1.html`, `about.html` and `guide.html` were deleted on 1 December 2026, once
they no longer matched the live pages. Those pages are hand edited from now on.
