"""Tests for Section 20 folder structure, Homepage Redesign (Part 1), and API resources."""

from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import SimpleTestCase


class Section20FolderStructureTests(SimpleTestCase):
    """Verify required Section 20 folders exist without unrequested UI/login folders."""

    def test_required_folders_exist(self) -> None:
        repo_root = Path(settings.REPO_ROOT)
        expected_dirs = [
            repo_root / "web" / "config",
            repo_root / "web" / "apps" / "content",
            repo_root / "web" / "templates",
            repo_root / "web" / "static",
            repo_root / "api" / "resources",
        ]
        for folder in expected_dirs:
            self.assertTrue(folder.is_dir(), f"Expected folder missing: {folder}")

    def test_no_login_or_common_ui_folders_created(self) -> None:
        repo_root = Path(settings.REPO_ROOT)
        disallowed = [
            repo_root / "web" / "apps" / "auth",
            repo_root / "web" / "apps" / "accounts",
            repo_root / "web" / "apps" / "login",
            repo_root / "web" / "templates" / "components",
            repo_root / "web" / "templates" / "auth",
        ]
        for folder in disallowed:
            self.assertFalse(folder.exists(), f"Unexpected folder exists: {folder}")


class HomepageRedesignTests(SimpleTestCase):
    """Verify Homepage Redesign (Part 1) renders all sections and navigation."""

    def test_homepage_renders_all_required_sections(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")

        for section_id in [
            'id="home"',
            'id="services"',
            'id="trust"',
            'id="process"',
            'id="pricing-cta"',
            'id="faqs"',
            'id="contact-cta"',
        ]:
            self.assertIn(section_id, html)

        self.assertIn("Class Assignment Help", html)
        self.assertIn("Request Assignment Help", html)
        self.assertNotIn("/login", html)
        self.assertNotIn("Sign in", html)

    def test_static_assets_resolve(self) -> None:
        self.assertIsNotNone(finders.find("styles.css"))
        self.assertIsNotNone(finders.find("main.js"))


class ApiResourcesTests(SimpleTestCase):
    """Verify API resource endpoints under api/resources."""

    def test_health_resource(self) -> None:
        response = self.client.get("/api/resources/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_homepage_resource(self) -> None:
        response = self.client.get("/api/resources/homepage/")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        for key in ("hero", "services", "trust", "process", "pricing_cta", "faqs", "contact_cta"):
            self.assertIn(key, payload)

    def test_inquiry_resource_validation_and_estimate(self) -> None:
        bad_response = self.client.post(
            "/api/resources/inquiry/",
            data={},
            content_type="application/json",
        )
        self.assertEqual(bad_response.status_code, 400)

        good_response = self.client.post(
            "/api/resources/inquiry/",
            data={
                "name": "Alex Morgan",
                "email": "alex@university.edu",
                "subject": "Macroeconomics Essay",
                "pages": 4,
                "turnaround": "priority",
                "level": "undergraduate",
            },
            content_type="application/json",
        )
        self.assertEqual(good_response.status_code, 200)
        body = good_response.json()
        self.assertTrue(body["ok"])
        self.assertEqual(body["estimate"]["estimated_usd"], 76.0)
