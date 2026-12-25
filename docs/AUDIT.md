# Engineering audit — portfolio site

Review date: 2026-12-22. Changes are local on `portfolio/engineering-review`. No source files were deleted, no history was rewritten, and nothing was pushed or deployed. See [INVENTORY.md](INVENTORY.md) for the original tracked-file list and metadata-only history scan.

The review combines whole-tree text scanning, source inspection, and focused regression tests. It does not establish that every business workflow works, that all security issues have been found, or that the application is production-ready. No real user data or live third-party credentials were used in tests.

## Proposed changes

- Separate authored CSS and JavaScript into `assets/` without adding a build system.
- Let the rest of the script initialize if AOS is unavailable; avoid invalid scroll percentages on non-scrollable pages and invalid selectors for `#` links.
- Remove the timer-based contact delivery claim; preserve native provider submission.
- Add `noopener noreferrer` for new-tab links.
- Replace unavailable demo links with honest labels, replace unmeasured learning percentages with qualitative text, and add source-backed Social Sphere/Code Hub cards.
- Describe OD and BATTY-NOTE in concrete terms instead of unsupported architecture/performance claims.
- Add HTML integrity and JavaScript behavior tests and CI.

## Open findings

| Priority | Evidence | Remaining work |
| --- | --- | --- |
| Medium | Third-party contact provider and embedded statistics widgets | Verify current service behavior and consent/privacy expectations before publishing. No message was sent. |
| Medium | Public résumé, contact details, and historical copies | Owner should confirm intended disclosure and currency. Files were retained; content is not reproduced in audit output. |
| Medium | CDN styles/scripts and no integrity hashes | Validate remote versions/availability and consider bundling or SRI. AOS failure tolerance is not full offline support. |
| Medium | Browser effects, dark mode, and mobile layout | Perform real-browser responsive/accessibility testing; current unit checks use stubs and do not establish visual correctness. |
| Low | Existing career/learning copy and third-party stats | Verify currency before publishing; no new employment, usage, or performance claims were invented. |

## Dependencies and verification

- No npm dependencies, application backend, or build step. External assets include versioned Tailwind CSS 2.2.19, AOS 2.3.1, Font Awesome 6.0.0, and Devicon 2.15.1 URLs already present in source. No claim is made that these are the latest or vulnerability-free versions.
- Node.js 26.0.0 syntax check passed.
- **Three JavaScript behavior tests and six HTML integrity tests passed.**
- No browser visual review, external link availability check, résumé validation, accessibility certification, or contact-provider delivery test occurred.
- CI uses Node.js 22 and Python 3.12; no remote run occurred.
