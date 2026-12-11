"""Views for the public website content app."""

from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

from web.apps.content.data import (
    get_contact_context,
    get_homepage_context,
    get_pricing_context,
    get_service_detail_context,
    get_services_overview_context,
    get_subject_detail_context,
    get_subjects_overview_context,
    get_why_us_context,
)


def home_view(request: HttpRequest) -> HttpResponse:
    """Render the redesigned Class Assignment Help homepage (Part 1)."""
    return render(request, "home.html", get_homepage_context())


def services_overview_view(request: HttpRequest) -> HttpResponse:
    """Render the client-approved Academic Support Services overview page."""
    return render(request, "services_overview.html", get_services_overview_context())


def service_detail_view(request: HttpRequest, slug: str) -> HttpResponse:
    """Render the detail page for a single academic support service."""
    context = get_service_detail_context(slug)
    if context is None:
        raise Http404("Academic service not found.")
    return render(request, "service_detail.html", context)


def subjects_overview_view(request: HttpRequest) -> HttpResponse:
    """Render the academic subject/category directory page."""
    return render(request, "subjects_overview.html", get_subjects_overview_context())


def subject_detail_view(request: HttpRequest, slug: str) -> HttpResponse:
    """Render the detail page for a single subject category."""
    context = get_subject_detail_context(slug)
    if context is None:
        raise Http404("Subject category not found.")
    return render(request, "subject_detail.html", context)


def why_us_view(request: HttpRequest) -> HttpResponse:
    """Render the dedicated Why Us page explaining quality standards and proof."""
    return render(request, "why_us.html", get_why_us_context())


def pricing_view(request: HttpRequest) -> HttpResponse:
    """Render the dedicated Pricing & Quote Estimator page."""
    return render(request, "pricing.html", get_pricing_context())


def contact_view(request: HttpRequest) -> HttpResponse:
    """Render the dedicated Contact Us page with quote/inquiry submission."""
    return render(request, "contact_us.html", get_contact_context())
