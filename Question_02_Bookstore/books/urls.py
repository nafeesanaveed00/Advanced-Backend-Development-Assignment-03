"""
URL patterns for the books app (Question 02).
"""
from django.urls import path

from . import views

app_name = "books"

urlpatterns = [
    # /books/  -> list of all books
    path("books/", views.book_list, name="book_list"),
    # /book/1/  -> details of one book
    path("book/<int:book_id>/", views.book_detail, name="book_detail"),
    # /book/1/update/  -> edit a book
    path("book/<int:book_id>/update/", views.book_update, name="book_update"),
    # /book/1/delete/  -> delete a book
    path("book/<int:book_id>/delete/", views.book_delete, name="book_delete"),
]
