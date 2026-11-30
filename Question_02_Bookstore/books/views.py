"""
Views for the bookstore app (Question 02).

All database work is done through the Django ORM. get_object_or_404()
returns an HTTP 404 page when a book with the given ID does not exist.
"""
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from .forms import BookForm
from .models import Book


@require_GET
def book_list(request):
    """/books/ -> display all books available in the bookstore."""
    books = Book.objects.all()
    return render(request, "books/book_list.html", {"books": books})


@require_GET
def book_detail(request, book_id):
    """/book/<int:book_id>/ -> display the details of one book."""
    book = get_object_or_404(Book, pk=book_id)
    return render(request, "books/book_detail.html", {"book": book})


@require_http_methods(["GET", "POST"])
def book_update(request, book_id):
    """
    /book/<int:book_id>/update/
    GET  -> show a form pre-filled with the book's current details.
    POST -> validate the submitted data and save the changes.
    """
    book = get_object_or_404(Book, pk=book_id)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, f"'{book.title}' was updated successfully.")
            return redirect("books:book_detail", book_id=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, "books/book_form.html", {"form": form, "book": book})


@require_http_methods(["GET", "POST"])
def book_delete(request, book_id):
    """
    /book/<int:book_id>/delete/
    GET  -> ask the user to confirm the deletion.
    POST -> delete the book from the database.
    """
    book = get_object_or_404(Book, pk=book_id)
    if request.method == "POST":
        title = book.title
        book.delete()
        messages.success(request, f"'{title}' was deleted successfully.")
        return redirect("books:book_list")
    return render(request, "books/book_confirm_delete.html", {"book": book})
