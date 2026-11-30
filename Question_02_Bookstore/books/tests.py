"""
Automated tests for Question 02 (bookstore CRUD).
"""
import io
from datetime import date
from decimal import Decimal

from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from .models import Book


class BookViewTests(TestCase):

    def setUp(self):
        self.book = Book.objects.create(
            title="Fluent Python",
            author="Luciano Ramalho",
            isbn="9781492056355",
            price=Decimal("59.99"),
            published_date=date(2022, 4, 1),
            stock=5,
        )

    def test_book_list(self):
        response = self.client.get("/books/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Fluent Python")

    def test_book_detail(self):
        response = self.client.get(f"/book/{self.book.id}/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Luciano Ramalho")
        self.assertContains(response, "9781492056355")

    def test_invalid_id_returns_404(self):
        for url in ("/book/9999/", "/book/9999/update/", "/book/9999/delete/"):
            self.assertEqual(self.client.get(url).status_code, 404)

    def test_update_form_is_prefilled(self):
        response = self.client.get(f"/book/{self.book.id}/update/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'value="Fluent Python"')
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_update_saves_changes(self):
        response = self.client.post(f"/book/{self.book.id}/update/", {
            "title": "Fluent Python (2nd Edition)",
            "author": "Luciano Ramalho",
            "isbn": "9781492056355",
            "price": "64.50",
            "published_date": "2022-04-01",
            "stock": 7,
            "description": "Updated description",
        })
        self.assertRedirects(response, reverse("books:book_detail", args=[self.book.id]))
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Fluent Python (2nd Edition)")
        self.assertEqual(self.book.price, Decimal("64.50"))
        self.assertEqual(self.book.stock, 7)

    def test_update_with_invalid_data_is_rejected(self):
        response = self.client.post(f"/book/{self.book.id}/update/", {
            "title": "",
            "author": "Someone",
            "isbn": "abc",
            "price": "-5",
            "published_date": "2022-04-01",
            "stock": 1,
        })
        self.assertEqual(response.status_code, 200)
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Fluent Python")

    def test_delete_confirmation_page(self):
        response = self.client.get(f"/book/{self.book.id}/delete/")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Book.objects.filter(pk=self.book.id).exists())

    def test_delete_removes_book(self):
        response = self.client.post(f"/book/{self.book.id}/delete/")
        self.assertRedirects(response, reverse("books:book_list"))
        self.assertFalse(Book.objects.filter(pk=self.book.id).exists())

    def test_csrf_is_enforced(self):
        csrf_client = Client(enforce_csrf_checks=True)
        response = csrf_client.post(f"/book/{self.book.id}/delete/")
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Book.objects.filter(pk=self.book.id).exists())

    def test_seed_books_command(self):
        output = io.StringIO()
        call_command("seed_books", stdout=output)
        # setUp already created "Fluent Python", so only 3 new books are added.
        self.assertEqual(Book.objects.count(), 4)
        self.assertIn("3 sample book(s) added", output.getvalue())
