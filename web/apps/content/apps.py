"""App configuration for public website content."""

from django.apps import AppConfig


class ContentConfig(AppConfig):
    """Configuration for the public website content app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "web.apps.content"
    label = "content"
    verbose_name = "Public Website Content"
