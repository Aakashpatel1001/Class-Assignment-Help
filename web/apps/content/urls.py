"""URL patterns for the public website content app."""

from django.urls import path

from web.apps.content.views import (
    contact_view,
    home_view,
    pricing_view,
    service_detail_view,
    services_overview_view,
    subject_detail_view,
    subjects_overview_view,
    why_us_view,
)

app_name = "content"

urlpatterns = [
    path("", home_view, name="home"),
    path("why-us/", why_us_view, name="why_us"),
    path("services/", services_overview_view, name="services_overview"),
    path("services/<slug:slug>/", service_detail_view, name="service_detail"),
    path("subjects/", subjects_overview_view, name="subjects_overview"),
    path("subjects/<slug:slug>/", subject_detail_view, name="subject_detail"),
    path("pricing/", pricing_view, name="pricing"),
    path("contact/", contact_view, name="contact"),
]
