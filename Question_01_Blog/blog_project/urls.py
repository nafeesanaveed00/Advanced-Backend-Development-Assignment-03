"""
Root URL configuration for blog_project.

Every URL that starts with "blog/" is handed over to the blog app's urls.py.
"""
from django.urls import include, path

urlpatterns = [
    path("blog/", include("blog.urls")),
]
