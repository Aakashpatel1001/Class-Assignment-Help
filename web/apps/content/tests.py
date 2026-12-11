"""Tests for Section 20 folder structure, Homepage Redesign (Part 1), and API resources."""

import html
from pathlib import Path

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import SimpleTestCase

from web.apps.content.data import NAVIGATION_ITEMS, SERVICES_CATALOG, SUBJECT_CATEGORIES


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
        self.assertIn("₹399", html)
        self.assertNotIn("$14", html)
        self.assertNotIn("/login", html)
        self.assertNotIn("Sign in", html)

        nav_block = html.split('id="primary-navigation"')[1].split("</nav>")[0]
        self.assertNotIn("Process", nav_block)
        self.assertNotIn("FAQs", nav_block)
        self.assertEqual(
            [item["label"] for item in NAVIGATION_ITEMS],
            ["Home", "Why Us", "Services", "Subjects", "Pricing", "Contact Us"],
        )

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
                "name": "Aarav Patel",
                "email": "aarav@college.edu.in",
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
        self.assertEqual(body["estimate"]["currency"], "INR")
        self.assertEqual(body["estimate"]["estimated_inr"], 2196)

    def test_services_and_subjects_resources(self) -> None:
        services_res = self.client.get("/api/resources/services/")
        self.assertEqual(services_res.status_code, 200)
        services_data = services_res.json()
        self.assertEqual(len(services_data["services"]), len(SERVICES_CATALOG))
        self.assertIn("standard_inclusions", services_data)

        subjects_res = self.client.get("/api/resources/subjects/")
        self.assertEqual(subjects_res.status_code, 200)
        self.assertEqual(len(subjects_res.json()["subjects"]), len(SUBJECT_CATEGORIES))


class AcademicSupportServicesTests(SimpleTestCase):
    """Verify Service Overview, Service Detail, and Subject/Category pages."""

    def test_services_overview_page(self) -> None:
        response = self.client.get("/services/")
        self.assertEqual(response.status_code, 200)
        rendered = response.content.decode("utf-8")
        self.assertIn("Client-Approved Services", rendered)
        for service in SERVICES_CATALOG:
            self.assertIn(html.escape(service["title"]), rendered)
            self.assertIn(f"/services/{service['slug']}/", rendered)

    def test_every_service_detail_page_renders_and_unknown_returns_404(self) -> None:
        for service in SERVICES_CATALOG:
            response = self.client.get(f"/services/{service['slug']}/")
            self.assertEqual(response.status_code, 200)
            rendered = response.content.decode("utf-8")
            self.assertIn(html.escape(service["title"]), rendered)
            self.assertIn("Deliverables &amp; Scope Breakdown", rendered)

        missing = self.client.get("/services/non-existent-service/")
        self.assertEqual(missing.status_code, 404)

    def test_subjects_overview_and_category_detail_pages(self) -> None:
        directory_res = self.client.get("/subjects/")
        self.assertEqual(directory_res.status_code, 200)
        directory_html = directory_res.content.decode("utf-8")
        for subject in SUBJECT_CATEGORIES:
            self.assertIn(html.escape(subject["title"]), directory_html)
            self.assertIn(f"/subjects/{subject['slug']}/", directory_html)

            detail_res = self.client.get(f"/subjects/{subject['slug']}/")
            self.assertEqual(detail_res.status_code, 200)
            detail_html = detail_res.content.decode("utf-8")
            self.assertIn(html.escape(subject["title"]), detail_html)
            self.assertIn("Covered Coursework Topics", detail_html)

        missing_subject = self.client.get("/subjects/unknown-department/")
        self.assertEqual(missing_subject.status_code, 404)


class WhyUsPageTests(SimpleTestCase):
    """Verify the dedicated Why Us page renders pillars, comparison, and proof."""

    def test_why_us_page_renders(self) -> None:
        response = self.client.get("/why-us/")
        self.assertEqual(response.status_code, 200)
        rendered = response.content.decode("utf-8")
        self.assertIn("Built on Academic Rigor, Originality, and Accountability", rendered)
        self.assertIn("Vetted Subject-Matter Mentors", rendered)
        self.assertIn("How Our Academic Workflow Compares", rendered)
        self.assertIn("Aarav P.", rendered)


class ContactPageTests(SimpleTestCase):
    """Verify the dedicated Contact Us page renders and submits inquiries."""

    def test_contact_page_renders_form_and_channels(self) -> None:
        response = self.client.get("/contact/")
        self.assertEqual(response.status_code, 200)
        rendered = response.content.decode("utf-8")
        self.assertIn("Share Your Assignment Brief", rendered)
        self.assertIn('id="inquiry-form"', rendered)
        self.assertIn("₹399/pg", rendered)
        self.assertIn("support@classassignmenthelp.in", rendered)


class PricingPageTests(SimpleTestCase):
    """Verify the dedicated Pricing page renders INR plans, calculator, and rates table."""

    def test_pricing_page_renders(self) -> None:
        response = self.client.get("/pricing/")
        self.assertEqual(response.status_code, 200)
        rendered = response.content.decode("utf-8")
        self.assertIn("Clear, Deadline-Based ₹ INR Rates", rendered)
        self.assertIn("₹399", rendered)
        self.assertIn("₹549", rendered)
        self.assertIn("₹749", rendered)
        self.assertIn("Interactive INR Estimate Calculator", rendered)
        self.assertIn("Starting Rates Across Support Tracks", rendered)
