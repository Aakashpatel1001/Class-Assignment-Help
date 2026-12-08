"""Root URL configuration for Class Assignment Help."""

from django.urls import include, path

urlpatterns = [
    path("", include("web.apps.content.urls")),
    path("api/resources/", include("api.resources.urls")),
]
