# Short application launch — December 9, 2026

Production baseline: Netlify deployment `6b19f49b4b1f90737be7478b` for site `13d09dde-0bb8-4a7d-aef6-545af51f50a1`.

Production is manually deployed. The repository root index.html predates the live homepage. Use this directory's index.html as the homepage override, along with `/apply/` and `/quizzes/` from the repository root; preserve the existing deployment's other files and function hashes. This supersedes the December 7 header-only homepage override. Do not deploy the entire repository root over the existing live site.

The application has four screens: audience, three basic details, two audience-specific questions, and email plus review/permission. It collects seven answers including audience/email; the permission checkbox is separate. It contains no scoring. Switching audiences rebuilds the appropriate questions; Back retains answers during the current visit.

Submissions POST to the existing Netlify `contact` form, ID `6b074a02e9c640772a9cec65`, with `name`, `email`, `interest`, `message`, and `bot-field`. Application audience and answers are formatted into `message`. The existing submission-created function forwards those fields to HubSpot. No backend or function changes are needed. Keep this form ID and dispatch behavior intact.

Homepage quiz invitations now say Apply Here. The quiz hub and athlete/parent/professional quiz URLs hand off to /apply/, preserving query attribution. Existing score tools and other pages remain deployed.

Verified in the browser: all three audience paths and successful submissions; required audience selection; Back and audience switching; graduate select with unique element IDs; mobile layout at 507px and 320px with no horizontal overflow; legacy redirect with campaign attribution; desktop homepage. Three clearly labeled synthetic test applications were saved by Netlify and their HubSpot receipts all reported accepted. No automated marketing enrollment was added.

Static validation: application JavaScript syntax passes Node's syntax check. No package build command exists for this static site. Deployment validation compares full manifests, retains every pre-existing file, and preserves all function hashes.
