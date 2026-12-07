# Production header update

The live Netlify site (13d09dde-0bb8-4a7d-aef6-545af51f50a1) is manually deployed and has no Git build settings. The repository root homepage predates the live site. Do not deploy the repository root over production.

`header-overrides/index.html` and `header-overrides/style.css` are production overrides built from deployment `6b14c0e1a85121ea1da31804` on December 7, 2026. Only the header HTML and header-specific responsive CSS changed. Both header quiz links were removed. Login retains `/login/` and uses the existing `.btn` blue, hover and focus styles. All other navigation destinations and all non-header HTML remain identical to the baseline.

`header_buttons.py` reproduces the update from a fresh baseline containing `index.html` and `style.css`:

```
python3 deployment/header_buttons.py BASELINE_DIRECTORY OUTPUT_DIRECTORY
```

Existing deployment workflow: retain the current Netlify file manifest and all function hashes, replace only `/index.html` and `/style.css`, create a draft, upload only required changed files, verify the preview and unchanged manifest, then restore/publish the verified draft. Abort if production has changed since the baseline was captured. Never upload this directory as a complete site.

Validation: the build asserts that the HTML before and after the header is unchanged and all retained header destinations match. Browser checks confirmed desktop navigation at 1461 CSS pixels, menu expansion/collapse at 600 pixels and blue login visibility at 390 pixels. The tablet menu closes the prior gap between hidden desktop navigation and the mobile toggle. There is no package build command in this static repository.
