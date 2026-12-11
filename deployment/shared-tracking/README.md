# Shared tracking includes

Use these shared fragments on every HTML page. The existing GTM loader and iframe were copied verbatim from IronMind Elite's Speaking page. The TV block, including its privacy comment, was copied verbatim from the live IronMind Advisors homepage.

- `gtm-head.html`: high in `<head>`.
- `gtm-body.html`: immediately after `<body>`.
- `tv-head.html`: immediately after the GTM body fallback. The filename identifies its shared tracking include; it must run after `<body>` exists. The vendor code directly calls `document.body.appendChild`, so placing the unchanged, synchronous script in `<head>` causes an exception and prevents its TV pixels from initializing.

Run this after generating any HTML pages and before deploying:

```
python3 deployment/shared-tracking/install_tracking.py INPUT_HTML_TREE OUTPUT_HTML_TREE
```

The installer removes existing instances of these same tracking blocks before adding one of each, leaves other analytics untouched, includes redirect pages, and restores Netlify form-registration metadata on processed HTML. It preserves the TV block unchanged. The cumulative production overlay is `deployment/navigation-release/overrides/`; it remains a partial overlay, not a complete site.

Browser checks cover the homepage, Contact, Apply, Parents, Student-Athletes, Student Course, Certification, and Speaking. Each had one GTM loader, one TV script, the vendor-created pixel loader, and its two Trade Desk pixel images; no script errors were reported. Both vendor script URLs returned HTTP 200. These checks confirm installation/initialization, not TV attribution or dashboard reporting.
