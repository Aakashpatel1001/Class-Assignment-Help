"""API resource endpoints for public homepage data and quote/inquiry handling."""

from __future__ import annotations

import json
from typing import Any

from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_GET, require_POST

from web.apps.content.data import (
    SERVICES_CATALOG,
    STANDARD_INCLUSIONS,
    SUBJECT_CATEGORIES,
    get_homepage_context,
)

TURNAROUND_RATES = {
    "standard": {"label": "Standard (5-7 Days)", "rate": 399},
    "priority": {"label": "Priority (48-72 Hours)", "rate": 549},
    "express": {"label": "Express (24 Hours)", "rate": 749},
}

ACADEMIC_LEVEL_MULTIPLIER = {
    "high_school": 0.9,
    "undergraduate": 1.0,
    "graduate": 1.25,
}


@require_GET
def health_resource(request: HttpRequest) -> JsonResponse:
    """Return service health status for the API resources layer."""
    return JsonResponse({"status": "ok", "service": "class-assignment-help"})


@require_GET
def homepage_resource(request: HttpRequest) -> JsonResponse:
    """Expose structured homepage section data as a JSON resource."""
    return JsonResponse(get_homepage_context())


@require_GET
def services_resource(request: HttpRequest) -> JsonResponse:
    """Expose client-approved academic support services and standard inclusions."""
    return JsonResponse(
        {
            "services": SERVICES_CATALOG,
            "standard_inclusions": STANDARD_INCLUSIONS,
        }
    )


@require_GET
def subjects_resource(request: HttpRequest) -> JsonResponse:
    """Expose academic subject/category definitions."""
    return JsonResponse({"subjects": SUBJECT_CATEGORIES})


@require_POST
def inquiry_resource(request: HttpRequest) -> JsonResponse:
    """Validate a public assignment inquiry / quote request and return an estimate."""
    try:
        payload: dict[str, Any] = json.loads(request.body.decode("utf-8") or "{}")
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"ok": False, "error": "Invalid JSON payload."}, status=400)

    name = str(payload.get("name", "")).strip()
    email = str(payload.get("email", "")).strip()
    subject = str(payload.get("subject", "")).strip()
    turnaround = str(payload.get("turnaround", "priority")).strip().lower()
    level = str(payload.get("level", "undergraduate")).strip().lower()

    try:
        pages = int(payload.get("pages", 3))
    except (TypeError, ValueError):
        return JsonResponse({"ok": False, "error": "Pages must be an integer."}, status=400)

    if not name or not email or "@" not in email or not subject:
        return JsonResponse(
            {
                "ok": False,
                "error": "Please provide your name, a valid email, and the assignment subject.",
            },
            status=400,
        )

    if pages < 1 or pages > 100:
        return JsonResponse(
            {"ok": False, "error": "Page or module count must be between 1 and 100."},
            status=400,
        )

    rate_info = TURNAROUND_RATES.get(turnaround, TURNAROUND_RATES["priority"])
    multiplier = ACADEMIC_LEVEL_MULTIPLIER.get(level, 1.0)
    estimated_total = round(pages * rate_info["rate"] * multiplier)

    return JsonResponse(
        {
            "ok": True,
            "message": (
                f"Thank you, {name}. Your {subject} inquiry has been scoped "
                f"for {rate_info['label']} turnaround."
            ),
            "estimate": {
                "pages": pages,
                "turnaround": rate_info["label"],
                "currency": "INR",
                "estimated_inr": estimated_total,
            },
        }
    )
