# Advanced Back-End Development — Assignment 03

**Student:** Nafeesa Naveed (SAP ID: 70154461)
**Course:** Advanced Back-End Development (CS02338|11) — Fall 2026
**Instructor:** Tahir Ilyas
**Institution:** The University of Lahore, Faculty of Engineering and Technology, Department of Technology

## Assignment Overview

This repository contains two Django projects, one for each question of Assignment 03.

| Question | Project | Description |
|---|---|---|
| Question 01 (50 marks) | `Question_01_Blog` | Blog URL patterns using Django path converters (`int`, `slug`). Each view prints the values retrieved from the URL. |
| Question 02 (50 marks) | `Question_02_Bookstore` | Bookstore web application with a `Book` model (SQLite) and views to list, view, update and delete books. |

## Technologies Used

- Python 3.10+
- Django 5.2 / 6.x
- SQLite (Django's default database)
- HTML templates and CSS
- Visual Studio Code (project is ready to open as a folder)

## Project Structure

```
Advanced_Backend_Assignment_03/
├── Question_01_Blog/
│   ├── manage.py
│   ├── requirements.txt
│   ├── blog_project/          # settings.py, urls.py (root URLconf)
│   └── blog/                  # urls.py, views.py, tests.py
├── Question_02_Bookstore/
│   ├── manage.py
│   ├── requirements.txt
│   ├── bookstore_project/     # settings.py, urls.py (root URLconf)
│   ├── books/                 # models.py, forms.py, views.py, urls.py, admin.py, tests.py
│   │   ├── migrations/
│   │   └── management/commands/seed_books.py
│   ├── templates/             # base.html and books/*.html
│   └── static/css/style.css
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- pip

Each project has its own `requirements.txt` (`Django>=5.2,<7.0`).

## Installing Dependencies

From the repository root (Windows PowerShell):

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r Question_01_Blog/requirements.txt
```

On macOS/Linux use `source venv/bin/activate`. Both projects use the same dependency, so one virtual environment is enough.

## Running Question 01 — Blog URL Patterns

```powershell
cd Question_01_Blog
python manage.py check
python manage.py runserver
```

Open these URLs. Each view prints the URL values in the terminal running the server and also shows them in the browser:

| URL | View | Printed in terminal |
|---|---|---|
| http://127.0.0.1:8000/blog/ | `post_list` | `Displaying the list of all blog posts.` |
| http://127.0.0.1:8000/blog/2026/ | `posts_by_year` | `Year: 2026` |
| http://127.0.0.1:8000/blog/2026/11/ | `posts_by_month` | `Year: 2026, Month: 11` |
| http://127.0.0.1:8000/blog/example-blog-post/ | `post_detail` | `Slug: example-blog-post` |

Run the automated tests with `python manage.py test`.

## Running Question 02 — Bookstore Application

```powershell
cd Question_02_Bookstore
python manage.py migrate
python manage.py seed_books
python manage.py runserver
```

`seed_books` adds four sample books so the application can be tested. Then open:

| URL | Purpose |
|---|---|
| http://127.0.0.1:8000/books/ | List of all books |
| http://127.0.0.1:8000/book/1/ | Details of the book with ID 1 |
| http://127.0.0.1:8000/book/1/update/ | Form to update the book (GET shows the form, POST saves) |
| http://127.0.0.1:8000/book/1/delete/ | Confirmation page (GET), deletes the book (POST) |

A book ID that does not exist returns an HTTP 404 page. Forms are protected with Django's CSRF token.
Optionally, create an admin user with `python manage.py createsuperuser` and manage books at `/admin/`.

Run the automated tests with `python manage.py test`.

## Opening in Visual Studio Code

1. Open the `Advanced_Backend_Assignment_03` folder in VS Code (**File → Open Folder**).
2. Select the Python interpreter from the virtual environment (**Ctrl+Shift+P → Python: Select Interpreter**).
3. Use the integrated terminal (**Ctrl+`**) to run the commands above.
