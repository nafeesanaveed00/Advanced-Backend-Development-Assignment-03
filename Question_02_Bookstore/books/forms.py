"""
Forms for the bookstore app (Question 02).
"""
from django import forms

from .models import Book


class BookForm(forms.ModelForm):
    """ModelForm used to update a book's details."""

    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "price", "published_date", "stock", "description"]
        widgets = {
            "published_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_isbn(self):
        isbn = self.cleaned_data["isbn"].replace("-", "").strip()
        if not isbn.isdigit() or len(isbn) not in (10, 13):
            raise forms.ValidationError("ISBN must contain 10 or 13 digits.")
        return isbn
