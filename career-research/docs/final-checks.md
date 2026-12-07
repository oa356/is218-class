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

## Current publication and browser checks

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
