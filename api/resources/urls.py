"""URL routing for API resources."""

from django.urls import path

from api.resources.homepage import health_resource, homepage_resource, inquiry_resource

app_name = "api_resources"

urlpatterns = [
    path("health/", health_resource, name="health"),
    path("homepage/", homepage_resource, name="homepage"),
    path("inquiry/", inquiry_resource, name="inquiry"),
]
