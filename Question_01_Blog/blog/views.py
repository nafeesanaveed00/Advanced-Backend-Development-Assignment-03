"""
Views for the blog app (Question 01).

As required by the assignment, each view simply PRINTS the values it
receives from the URL. The values are printed to the server console
(the terminal running "python manage.py runserver") and are also
returned in the HTTP response so they can be seen in the browser.
"""
from django.http import HttpResponse


def post_list(request):
    """/blog/ -> list of all blog posts (no URL parameters)."""
    message = "Displaying the list of all blog posts."
    print(message)
    return HttpResponse(message)


def posts_by_year(request, year):
    """/blog/<int:year>/ -> posts published in a specific year."""
    print(f"Year: {year}")
    return HttpResponse(f"Blog posts published in year: {year}")


def posts_by_month(request, year, month):
    """/blog/<int:year>/<int:month>/ -> posts of a specific year and month."""
    print(f"Year: {year}, Month: {month}")
    return HttpResponse(f"Blog posts published in year: {year}, month: {month}")


def post_detail(request, slug):
    """/blog/<slug:slug>/ -> details of a single post identified by its slug."""
    print(f"Slug: {slug}")
    return HttpResponse(f"Details of the blog post with slug: {slug}")
