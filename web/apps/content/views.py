"""Views for the public website content app."""

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from web.apps.content.data import get_homepage_context


def home_view(request: HttpRequest) -> HttpResponse:
    """Render the redesigned Class Assignment Help homepage (Part 1)."""
    context = get_homepage_context()
    return render(request, "home.html", context)
