# Shared About / Log In header — December 10, 2026

This release supersedes the older header and application homepage overrides. Production baseline: `6b19f849580605c86d9fe4be`. Verified draft: `6b1b5933d33dc6ada8887a29`. Netlify site: `13d09dde-0bb8-4a7d-aef6-545af51f50a1`.

The user requested only the logo, About dropdown, and blue Log In in every page header. About links to Meet Kenny (`/#kenny`), Speaking Engagements (`/speaking/`), and Trainer Certification (`/certification/`). Login retains `/login/` and the established blue `#2855e8`, with `#1743d2` hover. All 59 non-redirect HTML pages share the same static header and scoped CSS/JS. Existing application, content, course, and review controls remain in the page body. Redirect-only legacy quiz URLs remain untouched and land on the updated application page.

`overrides/` contains exactly the 62 changed/new deploy files (59 HTML pages, the guarded old homepage menu helper, and two new shared header assets). These files are a partial production overlay, not a complete website. Preserve every other file and all existing function hashes from the current Netlify deployment. Do not deploy the repository root or this overlay alone as a complete site.

`build_navigation.py BASELINE_DIR OUTPUT_DIR` rebuilds HTML/header changes from a current baseline. Copy `assets/site-header-v1.css` and `assets/site-header-v1.js` from the release into the output's assets folder. Build assertions verify everything outside the replaced navigation and new asset references remains byte-identical. For resubmission of processed live HTML, Netlify form-registration attributes are restored on existing named POST forms; field names and actions do not change. Verify all existing form IDs remain intact after processing.

Validation: JavaScript syntax checks; full deployment manifest comparison with no deleted files and unchanged function hashes; all 21 existing form IDs preserved; 18 desktop route checks spanning the main layout families; seven 320px mobile checks with dropdown bounds and header overflow checks; dropdown Tab order, Enter, and Escape/focus restoration; actual navigation to Meet Kenny, Speaking, Certification, and Log In. Protected course/admin routes still send logged-out users to trainer login. No authentication or backend changes.

## Podcast menu addition

Added Podcast as the fourth About dropdown link on all 59 pages: `https://podcast.ironmindelite.com/#about`. Verified destination navigation in the browser and four-link dropdown bounds at 320px. This is a link-only update; existing page content, form fields, functions, header assets and login destination are preserved.

## Shared tracking update — December 11, 2026

The cumulative override now includes all 63 HTML pages, including the four legacy redirects. Both GTM-NJPP38RN (head loader plus body fallback) and the exact TV tracking script from the Advisors homepage are installed once per page. Run `deployment/shared-tracking/install_tracking.py` on every complete HTML build before deployment, including new pages. This step follows header generation.
