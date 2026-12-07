# Portfolio final verification

## December 7, 2026 — source checks before publication

Codex checked the actual Sites checkout containing the updated portfolio. These are automated source checks, not a classmate's experience or a live browser result.

| Check | Observed result |
| --- | --- |
| Required direct destinations | `portfolio.html` contains unique `finder`, `bench-bolt`, `portfolio-case-study`, and `improve-and-hand-off` targets. The established creative and group project anchors are preserved. |
| Unique IDs | All IDs were unique within each HTML page: 13 in `index.html`, 17 in `portfolio.html`, and 1 in `resume.html`. |
| Local destinations | All 43 local `href`/`src` references across the three HTML pages resolved to existing files. All 31 local fragment references resolved to an existing target. Query strings on the grid/notebook links were retained during the destination check. This check does not execute the layout script or open external URLs. |
| Existing content preserved | Compared against checkout `HEAD`: the portfolio masthead, introduction, maintenance analytics article, professional-profile section and Review 3 Integrated Build section were unchanged. |
| Existing files preserved | `dist/portfolio.css`, `dist/resume.html`, and `dist/index.html` matched checkout `HEAD` after normalizing line endings. |
| Contribution and evidence wording | Each of the three final-project articles includes its problem, solution/change, own role and AI assistance, checks/limitations, try/source links and peer issue. Local authenticated apps are identified as local; their public research pages are not presented as deployed authentication apps. |
| Current implementation evidence | Finder: eight tests passed on December 7 in 6.067 seconds, with Django 5.2.19 / WhiteNoise 6.12.0, system and migration checks passed, and [creative-app CI passed](https://github.com/oa356/is218-class/actions/runs/47885188681). Bench & Bolt: 16 local tests passed; [implementation CI](https://github.com/oa356/IS218_GroupCustomer/actions/runs/47879067193) passed on Ubuntu and Windows for commit `3a872ce`. Its later documentation update does not make that run a check of the new documentation head. [PR #2](https://github.com/ab2855/IS218_GroupCustomer/pull/2) remains unmerged. Test-suite durations are not human task times. |

The source check used Python's HTML parser to collect IDs and local references, checked files and fragment targets, and compared the protected sections/files with Git `HEAD`. It did not publish the Site or inspect rendered geometry.

## Pre-publication browser checklist (historical)

The publishing agent will append the actual results here after publication. Do not mark these passed from the source checks alone.

| Check | Observed result |
| --- | --- |
| Published portfolio and direct article URLs | Pending. Record the published URL and confirm the three articles and Improve & Hand Off checkpoint load. |
| Evidence grid and field notebook | Pending. Confirm both show the same current content and supporting links and that the layout controls select the intended presentation. |
| Narrow-screen reflow | Pending. Check at 320–430 CSS pixels; record whether the current page and résumé fit without horizontal overflow. |
| Keyboard reader path | Pending. Use Tab and Enter to reach a project, one check, résumé and profiles; record visible focus and the observed path. |
| Current external source and issue links | Pending. Open the current app setup, test/CI evidence, source repository and peer issues; record blocked or unavailable destinations. |
| Professional profiles and résumé | Pending for this publication. Preserve the established destinations; LinkedIn signed-out visibility and physical résumé printing remain separate checks. |

## Actual peer work still required

No human response, endorsement, hesitation, elapsed time or successful retry is supplied by these automated checks.

- **Portfolio:** A classmate compares the two layouts, distinguishes individual/team/AI work, opens project checks, and finds the résumé and profiles. Record the observation, decision/reason, accepted change/check, and same-reviewer retry in [portfolio issue #1](https://github.com/oa356/is218-class/issues/1).
- **Creative app:** Record the actual sign-in/search/bookmark task observation and any resulting fix/retry in [creative issue #2](https://github.com/oa356/is218-class/issues/2).
- **Group app:** The owner reviews/merges [PR #2](https://github.com/ab2855/IS218_GroupCustomer/pull/2); teammates personally cross-review the assigned work. Record the classmate's actual entry/find attempt, approximate seconds, decision and any retry in [repair queue issue #1](https://github.com/ab2855/IS218_GroupCustomer/issues/1). Live browser, phone and keyboard app checks remain pending.

Earlier observations remain in [checks.md](checks.md). They are historical evidence and do not establish that this publication has passed the current browser checks.

## Observed published-browser results — December 7, 2026

These results supersede the pending pre-publication checklist above. They were obtained by Codex operating Chrome, not by a human classmate.

- The published portfolio exposed all three direct article anchors and the Improve and Hand Off checkpoint. The grid and notebook layout controls selected the intended layout and both showed the same four case IDs.
- Both layouts fit at 320 and 390 CSS pixels without horizontal overflow: document widths were 305 and 375 pixels respectively. The résumé also measured 305 pixels within a 320-pixel viewport. A 430-pixel check was not repeated.
- Tab moved from the Finder project link to Bench & Bolt; Shift+Tab returned. A solid visible focus outline was observed. Enter activated the creative article, the portfolio case study and the résumé link. Profile keyboard activation was not separately repeated.
- The résumé opened and retained the established GitHub and LinkedIn destinations. Its outdated group-project summary was subsequently refreshed using the verified PR facts. LinkedIn signed-out access and physical printing were not tested.
- App sources, test files, issue records and CI evidence were verified through connected GitHub tools. Every external URL was not individually opened in Chrome.
- The creative public Review 4 anchor loaded. At 390 pixels its document width was 375 pixels, with no horizontal overflow. Enter-searching Chen returned Avery Chen; Jodran returned No match found, as expected for the literal baseline.

The public-page checks do not establish the authenticated Django or Flask browser journeys. Their live human walkthroughs, classmate feedback/change/retry, teammate cross-review and group PR owner review/merge remain pending. Text-only updates record these observations while preserving the existing CSS and article anchors.


## Later December 7 update — partner website

- Added [Ashlee’s public Bench & Bolt browser demo](https://ab2855.github.io/IS218-Portfolio/bench-and-bolt/) as the first project link and credited her contribution. The demo was opened and displayed the Customer screen, Owner screen · Demo, and its browser-local storage notice. No request was submitted during this opening check.
- GitHub confirms [PR #2](https://github.com/ab2855/IS218_GroupCustomer/pull/2) merged at 21:21:19 UTC on December 7 into commit f3b7d2e0c9ed2e1cd7e30e832637264b7dfca7c0. Earlier pending-merge observations above are historical.
- The current repository README distinguishes the browser-local public demo from the Python/SQLite customer receipt and protected owner workflow, whose public backend hosting is pending. The portfolio preserves that distinction.
- The earlier 16-test and CI results belong to the earlier staff implementation; they do not establish that later customer/owner changes passed a new run. Current live workflow, phone/keyboard, human peer retry and personal cross-review remain pending.


## Basketball arena redesign

Added a suspended jumbotron with four automatically rotating project screens, direct case links, a Bench & Bolt public demo link, manual project selection, previous/next and pause/play controls. The court, rafters, lighting, ticker and project preview art use local SVG, CSS and HTML; no external media or font dependency was added. The résumé and career research share the new dark arena palette. Print styling keeps the résumé on white.

Source checks passed: JavaScript syntax, git whitespace, unique IDs, local asset presence, and same-page fragment destinations across all three pages. Existing project/checkpoint IDs and the original maintenance category CSV link are retained. Reduced-motion preferences disable CSS motion and default the reel to paused. Manual project selection pauses the reel and ambient animations.

Local browser preview could not reach the loopback server. Published interaction and responsive checks follow after deployment; the earlier page checks above predate this redesign.

### Observed arena browser checks

Codex verified the published redesign in the in-app browser. All four manual project selectors displayed exactly one visible slide at full opacity and paused the rotation. Next wrapped from the fourth screen to the first. ArrowLeft on the first selector moved to the fourth project and displayed a solid focus outline. Play restarted automatic rotation; a later observation showed it had advanced from the maintenance screen to the portfolio screen. Pause stopped motion. The Bench & Bolt screen linked to the correct full case study and its target remained fully visible.

At 320 pixels, every slide had a 248-pixel screen with no content overflow and the document measured 305 pixels. At 390 pixels the document measured 375 pixels. Desktop at 1280 pixels measured 1265 pixels. The notebook layout retained all four case studies without overflow at 320 pixels. The résumé and career research also measured 305 pixels at 320, loaded the dark palette and condensed typography, and the résumé entrance settled to full opacity. Print and reduced-motion behavior were checked in source, not through browser emulation.

After these checks, keyboard focus handling was extended from the screen to the full carousel control area; explicit Play remains able to resume while its button retains focus. The final patch does not change the checked layouts or destinations.
