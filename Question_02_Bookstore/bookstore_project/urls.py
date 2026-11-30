"""
Root URL configuration for bookstore_project.

The books app defines /books/ and /book/<int:book_id>/... so it is
included at the site root. Visiting "/" redirects to the book list.
"""
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", RedirectView.as_view(pattern_name="books:book_list", permanent=False)),
    path("", include("books.urls")),
]
