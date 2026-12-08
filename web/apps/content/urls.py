"""URL patterns for the public website content app."""

from django.urls import path

from web.apps.content.views import home_view

app_name = "content"

urlpatterns = [
    path("", home_view, name="home"),
]
