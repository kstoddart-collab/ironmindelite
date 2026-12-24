# IronMind Elite Pros page (/pros/) — December 24, 2026

New page for professional athletes at `https://ironmindelite.com/pros/`. Production baseline: `6b2b2cca6abe603895fc9225`. Netlify site: `13d09dde-0bb8-4a7d-aef6-545af51f50a1`.

`overrides/pros/` holds the two new deploy files: `index.html` and `kenny-xterra-finish.jpg`. This is a partial production overlay, not a complete website. Preserve every other file and all function hashes from the current Netlify deployment. Do not deploy the repository root or this overlay alone as a complete site.

`index.html` contains the placeholder `<!--IME_HEADER-->`. At deploy time, replace it with the live `<header id="ime-site-header">…</header>` block copied unchanged from a current production page, so the page carries the same shared header as the rest of the site. Shared tracking is already installed (`deployment/shared-tracking/install_tracking.py`).

Copy decisions: mental performance and transition coaching (not therapy); the format is a private conversation; no price shown; a "coaching, not therapy" footer with a referral promise.
