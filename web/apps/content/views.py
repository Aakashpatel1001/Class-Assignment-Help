"""Views for the public website content app."""

from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

from web.apps.content.data import (
    get_homepage_context,
    get_service_detail_context,
    get_services_overview_context,
    get_subject_detail_context,
    get_subjects_overview_context,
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
