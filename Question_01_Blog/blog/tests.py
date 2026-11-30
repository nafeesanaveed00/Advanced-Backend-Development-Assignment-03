"""
Automated tests for Question 01.

They check that every URL resolves to the correct view, that the URL
converters pass the right Python types, and that each view prints the
values taken from the URL.
"""
import io
from contextlib import redirect_stdout

from django.test import SimpleTestCase
from django.urls import resolve, reverse

from . import views


class BlogUrlTests(SimpleTestCase):

    def get_and_capture(self, url):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            response = self.client.get(url)
        return response, buffer.getvalue().strip()

    def test_post_list(self):
        response, printed = self.get_and_capture("/blog/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(resolve("/blog/").func, views.post_list)
        self.assertEqual(printed, "Displaying the list of all blog posts.")

    def test_posts_by_year(self):
        response, printed = self.get_and_capture("/blog/2026/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(resolve("/blog/2026/").func, views.posts_by_year)
        self.assertEqual(resolve("/blog/2026/").kwargs, {"year": 2026})
        self.assertEqual(printed, "Year: 2026")

    def test_posts_by_month(self):
        response, printed = self.get_and_capture("/blog/2026/11/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(resolve("/blog/2026/11/").kwargs, {"year": 2026, "month": 11})
        self.assertEqual(printed, "Year: 2026, Month: 11")

    def test_post_detail(self):
        response, printed = self.get_and_capture("/blog/example-blog-post/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(resolve("/blog/example-blog-post/").func, views.post_detail)
        self.assertEqual(printed, "Slug: example-blog-post")

    def test_reverse_names(self):
        self.assertEqual(reverse("blog:posts_by_month", args=[2026, 11]), "/blog/2026/11/")
        self.assertEqual(reverse("blog:post_detail", args=["my-post"]), "/blog/my-post/")

    def test_invalid_url_returns_404(self):
        self.assertEqual(self.client.get("/blog/2026/11/extra/").status_code, 404)
