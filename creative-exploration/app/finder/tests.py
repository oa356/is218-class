from collections import Counter
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.sessions.models import Session
from django.test import Client, TestCase
from django.utils import timezone

from .models import Bookmark, Service
from .search import clean, literal, lookup, suggestions


class SearchTrial(TestCase):
    def test_strategy_against_conditional(self):
        services = list(Service.objects.order_by("name"))
        cases = [
            ("commuter", ["Commuter Café", "Commuter Lounge"]), (" ACADEMIC SUPPORT ", ["Math Tutoring", "Writing Center"]),
            ("cafe\u0301", ["Commuter Café"]), ("transit", ["Transit Desk"]),
            ("trasnit", ["Transit Desk"]), ("writng", ["Writing Center"]), ("lounje", ["Commuter Lounge"]),
            ("tutroing", ["Math Tutoring"]), ("comuter cafe", ["Commuter Café"]),
            ("zebra", []), ("volcano", []), ("jazz", []),
        ]
        scores = {"literal_only": Counter(), "selected": Counter()}
        for index, (query, expected) in enumerate(cases):
            with self.subTest(query=query):
                key = clean(query)
                direct = literal(key, services)
                baseline = ("Results", direct)
                if not direct:
                    fallback = suggestions(key, services)
                    if fallback:
                        baseline = ("Possible matches", fallback)
                label, hits = lookup(query, services)
                self.assertEqual((label, hits), baseline)
                names = [item.name for item in hits]
                if 4 <= index < 9:
                    self.assertEqual(label, "Possible matches")
                    self.assertIn(expected[0], names[:3])
                else:
                    self.assertEqual(names, expected)

                for strategy, candidate_names in (
                    ("literal_only", [item.name for item in direct]), ("selected", names)
                ):
                    score = scores[strategy]
                    if index < 4:
                        score["exact_order"] += candidate_names == expected
                    elif index < 9:
                        score["top_three_typos"] += expected[0] in candidate_names[:3]
                    else:
                        score["unrelated_suggestions"] += bool(candidate_names)

        self.assertEqual(scores["literal_only"], {
            "exact_order": 4, "top_three_typos": 0, "unrelated_suggestions": 0,
        })
        self.assertEqual(scores["selected"], {
            "exact_order": 4, "top_three_typos": 5, "unrelated_suggestions": 0,
        })


class AccountJourney(TestCase):
    password = "Riverbed-Sample-932"

    @classmethod
    def setUpTestData(cls):
        cls.a = get_user_model().objects.create_user("commuter_a", password=cls.password)
        cls.b = get_user_model().objects.create_user("commuter_b", password=cls.password)
        cls.service = Service.objects.get(name="Transit Desk")
        cls.save_url = f"/save/{cls.service.pk}/"

    def test_registration_and_credentials(self):
        fields = {"username": "new_student", "password1": self.password, "password2": self.password}
        self.assertRedirects(self.client.post("/signup/", fields), "/login/")
        self.assertContains(self.client.post("/signup/", fields), "already exists")
        self.assertContains(self.client.post("/login/", {"username": "new_student", "password": "wrong"}), "correct username")
        self.assertNotIn(settings.SESSION_COOKIE_NAME, self.client.cookies)
        self.assertRedirects(self.client.get("/"), "/login/?next=/")
        self.assertEqual(self.client.post(self.save_url).status_code, 302)
        self.assertFalse(Bookmark.objects.exists())
        self.assertRedirects(self.client.post("/login/", {"username": "new_student", "password": self.password}), "/")

    def test_repeat_save_and_private_dashboard(self):
        self.client.force_login(self.a)
        forged_owner = {"owner": self.b.pk}
        self.assertContains(self.client.post(self.save_url, forged_owner, follow=True), "Transit Desk saved.")
        original_bookmark = Bookmark.objects.get(owner=self.a, service=self.service)
        self.assertContains(
            self.client.post(self.save_url, forged_owner, follow=True),
            "Transit Desk is already in your bookmarks.",
        )
        self.assertEqual(Bookmark.objects.filter(owner=self.a).count(), 1)
        self.assertEqual(Bookmark.objects.get(owner=self.a, service=self.service), original_bookmark)
        self.assertFalse(Bookmark.objects.filter(owner=self.b).exists())

        self.client.logout()
        self.client.force_login(self.b)
        self.assertContains(self.client.get("/"), "No bookmarks yet")
        self.assertNotContains(self.client.get("/", {"owner": self.a.pk}), "Transit Desk")
        self.assertContains(self.client.post(self.save_url, {"owner": self.a.pk}, follow=True), "Transit Desk saved.")
        self.assertNotEqual(Bookmark.objects.get(owner=self.b, service=self.service), original_bookmark)
        self.client.logout()
        self.client.force_login(self.a)
        self.assertContains(self.client.get("/"), "Your bookmarks (1)")

    def test_expired_session_blocks_read_and_save_until_sign_in(self):
        browser = Client(enforce_csrf_checks=True)
        credentials = {"username": self.a.username, "password": self.password}
        browser.get("/login/")
        csrf_field = {"csrfmiddlewaretoken": browser.cookies[settings.CSRF_COOKIE_NAME].value}
        self.assertRedirects(browser.post("/login/", {**credentials, **csrf_field}), "/")
        csrf_field = {"csrfmiddlewaretoken": browser.cookies[settings.CSRF_COOKIE_NAME].value}
        self.assertRedirects(browser.post(self.save_url, csrf_field), "/")

        session_name = settings.SESSION_COOKIE_NAME
        session_key = browser.cookies[session_name].value
        changed = Session.objects.filter(session_key=session_key).update(expire_date=timezone.now() - timedelta(seconds=1))
        self.assertEqual(changed, 1)

        read_result = browser.get("/")
        self.assertRedirects(read_result, "/login/?next=/")
        self.assertNotContains(read_result, "Transit Desk", status_code=302)

        # Retry with the original cookie and a valid CSRF token after the GET clears it.
        browser.cookies[session_name] = session_key
        unsaved = Service.objects.get(name="Writing Center")
        self.assertRedirects(browser.post(f"/save/{unsaved.pk}/", csrf_field), "/login/")
        self.assertFalse(Bookmark.objects.filter(owner=self.a, service=unsaved).exists())

        self.assertRedirects(browser.post("/login/", {**credentials, **csrf_field}), "/")
        recovered = browser.get("/")
        self.assertContains(recovered, "Your bookmarks (1)")
        self.assertContains(recovered, "Transit Desk")

    def test_search_and_categories_use_the_same_private_bookmarks(self):
        self.client.force_login(self.a)
        search = self.client.get("/", {"q": "transit"})
        self.assertEqual(search.context["view_mode"], "search")
        self.assertContains(search, self.save_url)
        categories = self.client.get("/", {"view": "categories"})
        self.assertEqual(categories.context["view_mode"], "categories")
        self.assertContains(categories, "Transportation")
        self.assertContains(categories, self.save_url)

        category_save = self.client.post(self.save_url, {"view": "categories"}, follow=True)
        self.assertEqual(category_save.redirect_chain, [("/?view=categories", 302)])
        self.assertContains(category_save, "Transit Desk saved.")
        self.assertContains(category_save, "Your bookmarks (1)")
        search_repeat = self.client.post(self.save_url, {"view": "search", "q": "transit"}, follow=True)
        self.assertEqual(search_repeat.redirect_chain, [("/?q=transit", 302)])
        self.assertContains(search_repeat, "Transit Desk is already in your bookmarks.")
        self.assertContains(search_repeat, "Your bookmarks (1)")
        self.assertEqual(Bookmark.objects.filter(owner=self.a, service=self.service).count(), 1)

    def test_blank_unknown_and_save_method(self):
        self.client.force_login(self.a)
        self.assertContains(self.client.get("/", {"q": "   "}), "Enter a service name")
        self.assertEqual(self.client.get(self.save_url).status_code, 405)
        self.assertEqual(self.client.post("/save/987654/").status_code, 404)
        self.assertFalse(Bookmark.objects.exists())

    def test_csrf_and_logout_revocation(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.a)
        self.assertEqual(client.post(self.save_url).status_code, 403)
        client.get("/")
        stale = Client()
        stale.cookies["sessionid"] = client.cookies["sessionid"].value
        client.post("/logout/", {"csrfmiddlewaretoken": client.cookies["csrftoken"].value})
        self.assertRedirects(stale.get("/"), "/login/?next=/")
        self.assertEqual(stale.post(self.save_url).status_code, 302)
        self.assertFalse(Bookmark.objects.exists())

    def test_name_and_password_sessions(self):
        self.client.force_login(self.a)
        other = Client()
        other.force_login(self.a)
        self.client.post("/account/", {"display_name": "Avery", "owner": self.b.pk})
        self.assertContains(self.client.get("/"), "Signed in as Avery")
        self.b.refresh_from_db()
        self.assertEqual(self.b.first_name, "")
        fields = {"old_password": "wrong", "new_password1": "BlueSample-942!", "new_password2": "BlueSample-942!"}
        self.assertContains(self.client.post("/password/", fields), "incorrectly")
        fields["old_password"] = self.password
        self.assertRedirects(self.client.post("/password/", fields), "/")
        self.assertEqual(other.get("/").status_code, 302)
        self.assertFalse(other.login(username=self.a.username, password=self.password))
        self.assertTrue(other.login(username=self.a.username, password=fields["new_password1"]))
