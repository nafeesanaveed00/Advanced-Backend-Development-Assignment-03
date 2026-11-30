"""
Management command that adds sample books so the application can be tested.

Usage:  python manage.py seed_books
"""
from datetime import date
from decimal import Decimal

from django.core.management.base import BaseCommand

from books.models import Book

SAMPLE_BOOKS = [
    {
        "title": "Two Scoops of Django",
        "author": "Daniel and Audrey Feldroy",
        "isbn": "9780692915721",
        "price": Decimal("45.00"),
        "published_date": date(2020, 6, 1),
        "stock": 12,
        "description": "Best practices for the Django web framework.",
    },
    {
        "title": "Django for Beginners",
        "author": "William S. Vincent",
        "isbn": "9781735467207",
        "price": Decimal("39.99"),
        "published_date": date(2022, 3, 15),
        "stock": 8,
        "description": "Build websites with Python and Django.",
    },
    {
        "title": "Fluent Python",
        "author": "Luciano Ramalho",
        "isbn": "9781492056355",
        "price": Decimal("59.99"),
        "published_date": date(2022, 4, 1),
        "stock": 5,
        "description": "Clear, concise, and effective programming in Python.",
    },
    {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "9780132350884",
        "price": Decimal("42.50"),
        "published_date": date(2008, 8, 1),
        "stock": 10,
        "description": "A handbook of agile software craftsmanship.",
    },
]


class Command(BaseCommand):
    help = "Add sample books to the database (books whose ISBN already exists are skipped)."

    def handle(self, *args, **options):
        created_count = 0
        for data in SAMPLE_BOOKS:
            _, created = Book.objects.get_or_create(isbn=data["isbn"], defaults=data)
            created_count += int(created)
        self.stdout.write(self.style.SUCCESS(
            f"{created_count} sample book(s) added. Total books: {Book.objects.count()}"
        ))
