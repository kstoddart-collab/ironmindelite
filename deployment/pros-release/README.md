# IronMind Elite Pros page (/pros/) — December 24, 2026

New page for professional athletes at `https://ironmindelite.com/pros/`. Production baseline: `6b2b2cca6abe603895fc9225`. Netlify site: `13d09dde-0bb8-4a7d-aef6-545af51f50a1`.

`overrides/pros/` holds the two new deploy files: `index.html` and `kenny-xterra-finish.jpg`. This is a partial production overlay, not a complete website. Preserve every other file and all function hashes from the current Netlify deployment. Do not deploy the repository root or this overlay alone as a complete site.

`index.html` carries the shared `<header id="ime-site-header">…</header>` block copied unchanged from the production Contact page on December 24, 2026 (SHA-1 of the block: a30d462ddd283c09df127586ee8fc4ab7bdaba2c). Shared tracking is already installed (`deployment/shared-tracking/install_tracking.py`).

Copy decisions: mental performance and transition coaching (not therapy); the format is a private conversation; no price shown; a "coaching, not therapy" footer with a referral promise.

## Leah-led update — December 28, 2026

The page now presents IronMind Elite Pros as led by Leah Notarianni (strategic advisor): her advisement, Kenny's coaching and both networks. Adds `overrides/pros/leah-notarianni.jpg` and replaces `overrides/pros/index.html`. Production baseline for this update: `6b2d94d583d222287dd877b0`. Still a partial overlay: preserve every other file and all function hashes.

## Hidden page at /elite-pros/ — December 31, 2026

The December 29 "College-readiness audience cleanup" release redirects `/pros/*` to `/parents`. At the owner's request the pros page is now a hidden page at `/elite-pros/` (noindex, not in the menu or sitemap, reached by direct link and the printed handout). `overrides/elite-pros/` holds `index.html` and the two photos. It carries its own simple header instead of the shared parent-focused site header. The `/pros/` files and the redirect rules are left untouched. Production baseline for this update: `6b35a6b909251f8b1de667ec` or later. Still a partial overlay.
