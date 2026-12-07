# Campus Resource Finder · Creative project record

[Published programming research](https://is218-directory-search-exploration.akindemuyi18.chatgpt.site) · [Site source](dist/index.html) · [Repository](https://github.com/oa356/is218-class) · [Portfolio Plan site](https://is218-ai-career-research.akindemuyi18.chatgpt.site) · [Portfolio record](../career-research/README.md)

## Improve and Hand Off

**Review 4 · December 7, 2026.** [Published project record](https://is218-directory-search-exploration.akindemuyi18.chatgpt.site/#improve-and-hand-off) · [Runnable Django app and setup](app/README.md) · [Account and core-task tests](app/finder/tests.py) · [Passing CI run](https://github.com/oa356/is218-class/actions/runs/47885188681) · [Peer issue #2](https://github.com/oa356/is218-class/issues/2) · [Career research site](https://is218-ai-career-research.akindemuyi18.chatgpt.site/).

**Changed.** Added [GitHub Actions checks](../.github/workflows/creative-checks.yml) and this final handoff record. The authenticated Django application code is unchanged in this review. The public research site presents the research and evidence; the account-based application runs locally using the setup below.

**Checked.** On December 7, Codex ran the existing suite on Python **3.12.14**, Django **5.2.19** and WhiteNoise **6.12.0**: all **eight tests passed in 6.067 seconds**. `python manage.py check` reported no issues, and `python manage.py makemigrations --check --dry-run` reported no changes. [GitHub Actions run 47885188681](https://github.com/oa356/is218-class/actions/runs/47885188681), for [commit b68da0e](https://github.com/oa356/is218-class/commit/b68da0e), also passed the configuration, migration and test checks. The workflow runs for application/workflow changes on pushes and pull requests and can be started manually.

### Reproduce the local application

Clone [the repository](https://github.com/oa356/is218-class), then use the following commands from its root in WSL, Linux or macOS with Python 3.12+. The [application README](app/README.md) also carries the setup.

```sh
cd creative-exploration/app
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt

# Create the private key once for this local installation.
python -c 'from pathlib import Path; import secrets; p=Path(".django-key"); f=p.open("x"); p.chmod(0o600); f.write(secrets.token_urlsafe(48)); f.close()'

# Set this in each new terminal; reuse the same key and SQLite database.
export DJANGO_SECRET_KEY="$(cat .django-key)"
python manage.py migrate
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test --verbosity 2
python manage.py runserver
```

Open [the local app](http://127.0.0.1:8000/). The five services and locations are fictional. The local `db.sqlite3` stores accounts and bookmarks across restarts; the database, virtual environment and private key are ignored by Git. Use throwaway accounts for the review.

### Review the complete journey

Give a reviewer the task below and let them work through it without live coaching. Record what they actually observe in [issue #2](https://github.com/oa356/is218-class/issues/2).

1. **Account and core task.** Create a throwaway account, sign in and search for `trasnit`. Find **Transit Desk** under **Possible matches** and bookmark it. Check the immediate **Transit Desk saved.** message. Repeat the save and check **Transit Desk is already in your bookmarks.**; the bookmark count should remain one.
2. **Return and private history.** Sign out, then sign in again. Find Transit Desk in **Your bookmarks (1)** with its saved date. Switch between Search and Categories; both use the same saved record. Stop and restart the local server, then confirm the bookmark remains.
3. **Maintain the account.** Use **Display name** to change the displayed name. Use **Password** to change the password, supplying the current password. After signing out, the old password should fail and the new password should sign in; the changed name and bookmark should remain.
4. **Second account.** Sign out and create another throwaway account. Its private dashboard should start empty. It may independently bookmark the same service. Sign back into the first account and confirm its own saved record remains.

The automated suite additionally checks wrong credentials, duplicate registration, blank searches, an unknown service ID, rejected GET saves, missing CSRF tokens, forged owner values, expired sessions, logout revocation and revocation of another session after a password change. These are Codex-executed checks, separate from the reviewer's own experience.

### Final design and AI learning

The default **Search first** presentation serves a commuter who remembers part of a name; **Categories** supports browsing. Both use the same Django authentication, search, save and owner-filtered dashboard. [Views](app/finder/views.py) take ownership from the signed-in session; [models](app/finder/models.py) enforce one bookmark per user and service. The dashboard's count and dated recent bookmarks are the non-game equivalents of saved results and private history.

The [search implementation](app/finder/search.py) keeps literal matching and typo suggestions as separate functions in an ordered Strategy flow. The simpler conditional comparison produced the same labels and results on all **12** fixed cases. Keeping named steps makes the fallback independently replaceable, with an extra loop to trace. Literal results take priority; suggestions remain labeled **Possible matches** so a user checks the service before saving it.

Codex helped implement the application and presentations, proposed the Python typo fallback, ran the checks and added CI and handoff documentation. The expectation was typo recovery without disturbing literal results. On the five-service fixture, the fallback recovered **5/5** typo targets in the top three, preserved **4/4** literal lists and produced no suggestions for **3/3** unrelated inputs. Those results support this bounded catalog; the next experiment is to collect ambiguous queries and close service-name pairs from a commuter before changing the threshold. The lesson for the next build is to define expected cases first and verify authentication, ownership and stored results independently of the visible screen.

### Peer feedback and remaining handoff

A task-specific human observation, the owner's decision, a linked change and the same reviewer's retry are still **pending** in [issue #2](https://github.com/oa356/is218-class/issues/2). The earlier Codex walkthrough suggested save confirmation, and Review 3 implemented and checked that feedback; this does not establish a real peer's change-and-retry loop. The existing broad “app was good” statement gives no task-specific observation or retry evidence.

After the real walkthrough, record the page or step, what the reviewer saw, what they expected and why it mattered. Reply with a decision to act, investigate, defer or decline. For an accepted change, link the actual revision and checks, then ask the same reviewer to retry before closing the issue. CI and this handoff are complete; the real peer loop remains open.

## Integrated Build

**Review 3 · November 30, 2026.** [Published Integrated Build](https://is218-directory-search-exploration.akindemuyi18.chatgpt.site/#integrated-build) · [Run the Django app locally](app/) · [Repository](https://github.com/oa356/is218-class/tree/main/creative-exploration) · [Automated checks](app/finder/tests.py) · [Peer issue #2](https://github.com/oa356/is218-class/issues/2) · [Career research site](https://is218-ai-career-research.akindemuyi18.chatgpt.site/).

Create a throwaway account, sign in, search for `trasnit`, and bookmark **Transit Desk**. The app confirms the save. Sign out and sign in again to find it under **Your bookmarks (1)**. The dashboard shows the count and recent saves. Use **Display name** or **Password** to maintain the account. Password changes require the current password.

**How the parts connect.** Django authenticates the user, validates the submitted service ID and takes the bookmark owner from the session. SQLite stores a timestamped row with a unique owner and service pair. The dashboard reads the signed-in owner's rows, newest first. The same pair on a repeated request returns the existing bookmark. Django's password change flow keeps the current session active and invalidates other sessions for that account.

| Required check | Observed result on the integrated build |
| --- | --- |
| Wrong password | The sign-in form returned a credentials error and the private dashboard redirected to sign-in. |
| Second user | A second account started with zero bookmarks. Submitting another user's ID with the save still made the signed-in account the owner. Each user could save the same service independently. |
| Expired session | The check set the database session's expiry to a past date and reused the old cookie. The dashboard and save redirected to sign-in. A fresh login recovered the original bookmark. |
| Repeated save | Two posts for the same user and service returned to the dashboard. The second response confirmed the existing save. SQLite and the dashboard both showed one bookmark. |

**Verification.** From [the application directory](app/), run `python manage.py test` after installing the pinned requirements and setting `DJANGO_SECRET_KEY`. All eight tests passed on Django 5.2.19 and Python 3.12. The suite also checked logout, account changes, password-session revocation and a save visible in both layouts. A separate HTTP walkthrough used two independent cookie jars and a fresh SQLite file. After stopping and starting Django, the new password still worked and the saved name and bookmark reappeared.

### Presentation and design choice

| Presentation | Entry point | Tradeoff |
| --- | --- | --- |
| **Search first** (default) | The service query is the first control. A commuter can type a name or category. | Gets directly to the likely task if a student remembers part of a name. |
| **Browse by category** | Grouped resource cards are the main entry point. The same search is also available. | Supports exploration at the cost of more scanning for someone with a specific destination. |

Both presentations use the same five services, search algorithm, sign-in, save action and private dashboard. Search first is the provisional choice for a commuter who already has a task in mind. Desktop and mobile Chromium checks confirmed that Search and Categories both led to Transit Desk, both save messages appeared, and the bookmark returned after signing back in. A classmate's preference is still pending.

### AI and pattern experiment

Codex proposed and implemented the Python typo fallback, helped build the two presentations, and ran verification. The original trial called for all four literal queries to keep their order, at least four of five typo queries to put the intended service in the top three, and at most one of three unrelated queries to produce suggestions. On the fixed 12-query fixture, literal-only search recovered **0/5** typos. The selected fallback recovered **5/5** in the top three, preserved **4/4** literal result lists and suggested nothing for **3/3** unrelated inputs. The fixture has five fictional services. The next check is to collect ambiguous queries and close service-name pairs from a commuter and score the rankings against expected answers before adjusting the threshold.

The conditional and ordered strategies produced the same result and label on **12/12** cases. Keeping the named literal and suggestion steps makes each easy to replace independently. The cost is an extra loop to trace. The interface labels fuzzy results **Possible matches** and leaves the save decision to the user. The earlier [review issue](https://github.com/oa356/is218-class/issues/2) contains a Codex walkthrough that requested clearer save feedback. Review 3 adds the confirmation and checks both first and repeated saves.

### In-class partner task

With a throwaway account, find Transit Desk in each presentation and use its bookmark button. Read the first-save and already-bookmarked messages. Sign out and back in, then show the saved service in the private dashboard. Ask which layout made the first action clearer and where the reviewer hesitated. The specific walkthrough, decision and repeat check are **pending**. Record them in [issue #2](https://github.com/oa356/is218-class/issues/2) and swap roles in class.

## Review 2 · First working slice

[Runnable Django app](app/) · [Rule and account checks](app/finder/tests.py) · [Research site](https://is218-directory-search-exploration.akindemuyi18.chatgpt.site/#review-2) · [Peer issue #2](https://github.com/oa356/is218-class/issues/2)

A commuter can create an account, sign in, search the five fictional services, bookmark a result, sign out and find it on returning. The dashboard shows the signed-in user's count and recent saves. Display-name and password changes work. Django reads the owner from the session. SQLite enforces one bookmark per owner and service.

**Search decision.** The original plan proposed JavaScript and Fuse.js. This local slice uses Python's standard-library similarity score so search, rendered results and tests share one implementation. Literal name/category hits take priority. A typo fallback scores the full name and its individual words, requires 0.76 similarity and shows up to three suggestions. Two function-based Strategy implementations share an ordered list of services. The conditional alternative in the test calls the same functions explicitly. Both gave identical output on all 12 cases. Keeping an ordered pair of named strategies makes the fallback independently replaceable, at the cost of an extra loop.

**Observed November 18, 2026.** Six Django tests passed on Python 3.12 and Django 5.2.19. Four literal queries preserved their expected results and order, five typos returned the intended service in the top three, and three unrelated queries produced zero suggestions. The sample contains five services. The tests also covered invalid credentials, duplicate registration and saves, unknown IDs, CSRF, two-user isolation, revoked sessions, and display-name/password changes. A separate CSRF-enforced Django client registered, signed in, searched for `trasnit`, saved Transit Desk and signed out. A fresh Python process with a new session read the same bookmark from disk.

**AI contribution and limits.** Codex implemented the Review 1 resource-finder choice, proposed the Python fallback and ran the checks. The anticipated benefit was typo recovery without changing literal search order. The fixture met that expectation. Next, try ambiguous queries from a commuter before changing the threshold. Chromium could not start locally, so the visual walkthrough is unverified.

**Peer task (pending).** Using a throwaway account, search for `trasnit`, explain what “Possible matches” means, bookmark Transit Desk, sign out and find it again. Capture the classmate's actual observation in issue #2, record the decision, link the change and check, and have the same reviewer retry. The owner also participates as a reviewer in class.

## Plan

**Question** · Can typo-tolerant search help first-year commuters find campus services from half-remembered names while keeping correctly spelled searches predictable?

**Audience** · First-year commuter students finding a service between classes. A search-first screen suits someone with a task in mind. A category-first screen would help an orientation visitor explore what exists. Start with search and show categories on results. The small catalog and the need for typo assistance are assumptions.

**Dream** · A commuter can find the right campus service from an incomplete name and return to it later.

**Working promise** · Register and sign in, search a small campus service catalog, bookmark one result, return to a private dashboard, change a display name and password, then sign out.

| Concept | Bounded interaction and result | Tradeoff |
| --- | --- | --- |
| Campus resource finder | Search services by name or category. Save a unique bookmark and see the count and recent links. First screen starts with a search box and result list. | Builds on the tested lookup. Similar names can create misleading suggestions. |
| Between-class study planner | Select a subject and one of three preset durations. Save a plan and see recent plans and total planned minutes. First screen starts with a subject and duration form. | Simpler rules. It would test time planning and need its own evidence about preferred durations. |

**Choice** · Build the resource finder. The current browser demo uses four fictional names to test search. The application will start with a small synthetic service catalog.

## Five stories and expected results

| Story | Expected check |
| --- | --- |
| As a new student, I can register and return. | Sign up and sign in. A duplicate username or wrong password produces an error. |
| As a commuter, I can find and bookmark a service. | A valid name or category finds the expected resource. Blank queries show guidance, unknown resource IDs are rejected, and two saves leave one bookmark. |
| As a returning student, I can reopen my saved links. | A new dashboard has an empty state. Count and recent bookmarks survive a new session and restart. A second account cannot read or change the first account's records. |
| As a signed-in student, I can maintain my account. | Display name changes persist. Password change requires the current password, leaves the current session active, invalidates the other session, and rejects the old password at sign-in. |
| As a student leaving a shared device, I can sign out. | The old session cannot open the dashboard or save a bookmark. |

## Architecture and stack

`Browser and Django templates → Django forms, views and authentication → SQLite through the Django ORM`

Python with Django 5.2 handles form validation, authentication and sessions. A small JavaScript module searches the public catalog in the browser. For a save, the server validates the resource ID, requires a signed-in session and CSRF protection, and takes the owner from that session. The database stores users, resources and timestamped bookmarks with a unique owner/resource pair. Dashboard reads filter by owner. Account edits apply to the signed-in account. Use Django's test client with synthetic users, then verify the complete journey in a browser.

## Research and experiment

Original sources checked November 12, 2026.

- ECMAScript defines literal substring search and NFC normalization. Use those operations for a deterministic baseline. [ECMAScript includes](https://tc39.es/ecma262/multipage/text-processing.html#sec-string.prototype.includes) · [ECMAScript normalize](https://tc39.es/ecma262/multipage/text-processing.html#sec-string.prototype.normalize)
- Fuse.js documents approximate matches and scores. Test the interpretation that ranked suggestions can recover typos in this small catalog. [Fuse.js docs](https://www.fusejs.io/)
- Django documents password hashing and session invalidation, along with CSRF protection for internal forms. Apply those patterns and independently test two-user isolation. [Authentication](https://docs.djangoproject.com/en/5.2/topics/auth/default/) · [CSRF](https://docs.djangoproject.com/en/5.2/howto/csrf/)
- SQLite is designed for local application storage and has tradeoffs with concurrent writers. Choose it for the small local app. [SQLite use cases](https://www.sqlite.org/whentouse.html)

**Experiment** · Compare literal search with a fallback labeled “Possible matches.” Give both 12 labeled queries against the same synthetic catalog, including similar names. Expect at least four of five typos to place the intended result in the top three, all four literal queries to keep their result order, and at most one of three unrelated queries to get suggestions. Stop after 45 minutes if the criteria fail or the rankings are unclear. Keep literal search with a prompt to try a shorter query.

**Pattern trial** · Compare an inline conditional with separate literal and fuzzy search functions that return the same result shape. Run the same cases on each. Keep the structure that makes the results and fallback easiest to trace.

AI helped draft the alternatives, fixture and planned checks. The source claims were checked against original documentation. Independently specified queries were used to check the baseline. Next, record the chosen threshold and actual search errors before deciding whether to add suggestions.

## Review 1 verification at the planning stage

| Status | Check and result |
| --- | --- |
| Observed · November 11 | Five local baseline cases matched expectations. Uppercase with spaces found Ben Park, `Chen` found Avery Chen, the decomposed accent found Amélie Laurent, and `Jodran` and `ZZZ` returned no match. The published demo also returned Avery Chen for `Chen`. [Baseline evidence](https://is218-directory-search-exploration.akindemuyi18.chatgpt.site/#checks) |
| Observed · November 12 | Reran the five baseline form checks and confirmed a blank query prompts for a name. All six passed. All seven local navigation links resolved, and the plan contains five stories. |
| Observed on the live site · November 12 | The browser returned Avery Chen for `Chen`, showed no match for `Jodran`, and prompted for a name on blank input. Followed the links between the Creative Project and Portfolio sites in both directions. [Live baseline](https://is218-directory-search-exploration.akindemuyi18.chatgpt.site/#checks) |
| Planned | Compare fuzzy suggestions and the two search structures on the 12 labeled queries. |
| Planned | Implement and test the account journey, server validation, duplicate saves, ownership, restart persistence and session behavior. |
| Pending | Partner opens the Fuse.js source, tries the two baseline queries, explains the fallback choice and identifies an assumption. Record the observation, the owner decision and any linked change, then ask the partner to retry. [Open peer review issue](https://github.com/oa356/is218-class/issues/2) |

[Course project brief](https://github.com/kaw393939/is218-studio/blob/main/docs/projects/individual.md)


