"""
URL patterns for the blog app (Question 01).

Order matters: the <int:...> patterns are placed BEFORE the <slug:slug>
pattern. A slug may also contain only digits (e.g. "2026"), so if the slug
pattern came first, /blog/2026/ would be treated as a slug instead of a year.
"""
from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    # /blog/
    path("", views.post_list, name="post_list"),
    # /blog/2026/
    path("<int:year>/", views.posts_by_year, name="posts_by_year"),
    # /blog/2026/11/
    path("<int:year>/<int:month>/", views.posts_by_month, name="posts_by_month"),
    # /blog/example-blog-post/
    path("<slug:slug>/", views.post_detail, name="post_detail"),
]
