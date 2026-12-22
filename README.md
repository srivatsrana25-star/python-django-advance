# Python Django Advance — Assessments 1 to 5

Complete, topic-wise implementation of all 5 Django assessments in a single runnable project (`myproject` + `myapp`).

---

## Topic-Wise Index

### Assessment 1: Project Setup, Architecture & Routing
Docs: [assessment_1_project_setup_routing.md](assessments/assessment_1_project_setup_routing.md)

| Question | Topic | Where Implemented |
| :--- | :--- | :--- |
| Q1 | Project Initialization & Registration (`myapp` in `INSTALLED_APPS`, basic GET `HttpResponse`) | `myproject/settings.py`, `myproject/urls.py`, `myapp/urls.py`, `myapp/views.py` (`hello_view`) |
| Q2 | Dynamic URL Routing (`<int:student_id>/`) | `myapp/urls.py`, `myapp/views.py` (`student_detail`) |
| Q3 | Environment Settings & Security Flags (`ALLOWED_HOSTS`, `DEBUG = False` implications) | `myproject/settings.py`, `templates/404.html`, `templates/500.html`, Assessment 1 doc |

### Assessment 2: Models, Migrations & Django ORM
Docs: [assessment_2_models_migrations_orm.md](assessments/assessment_2_models_migrations_orm.md)

| Question | Topic | Where Implemented |
| :--- | :--- | :--- |
| Q1 | Schema Definition & Relationships (`Course`, `Student`, unique `email`, `ForeignKey`) | `myapp/models.py` |
| Q2 | Migration Lifecycle (`makemigrations`, `migrate`) | Commands documented in Assessment 2 doc & Setup below |
| Q3 | Complex QuerySet Filtering (`filter(age__gte=18)`, `Q` OR/AND/NOT) | `myapp/orm_queries.py`, `myapp/views.py` (`student_list_view`) |
| Q4 | Aggregations & Calculations (`aggregate(Avg('age'))`) | `myapp/orm_queries.py`, `templates/myapp/student_list.html` |

### Assessment 3: Views, Forms & Class-Based Views (CBVs)
Docs: [assessment_3_views_forms_cbvs.md](assessments/assessment_3_views_forms_cbvs.md)

| Question | Topic | Where Implemented |
| :--- | :--- | :--- |
| Q1 | Function-Based View (`book_list`) | `myapp/views.py` (`/books/fbv/`) |
| Q2 | Generic `ListView` Conversion (`BookListView`) | `myapp/views.py` (`/books/`) |
| Q3 | Form Creation & Redirects (`BookCreateView`, `reverse_lazy`) | `myapp/views.py` (`/books/create/`), `myapp/forms.py` |
| Q4 | Context Customization (`get_context_data()`) | `myapp/views.py` (`BookListView`), `templates/myapp/book_list.html` |

### Assessment 4: Templates & Static Files
Docs: [assessment_4_templates_static_files.md](assessments/assessment_4_templates_static_files.md)

| Question | Topic | Where Implemented |
| :--- | :--- | :--- |
| Q1 | Layout & Template Inheritance (`base.html` & child templates) | `templates/base.html`, `templates/home.html`, `templates/myapp/*.html` |
| Q2 | Dynamic Template Logic (`{% for %}`, `{% empty %}`, `{% if %}`) | `templates/myapp/book_list.html`, `templates/myapp/student_list.html` |
| Q3 | Static File Asset Linking (`STATICFILES_DIRS`, `{% load static %}`, `style.css`) | `myproject/settings.py`, `templates/base.html`, `static/css/style.css` |
| Q4 | Custom Template Filters (`truncate_words`, `format_date`, `currency`) | `myapp/templatetags/custom_filters.py`, `templates/myapp/book_list.html` |

### Assessment 5: Admin Panel Administration & Auth
Docs: [assessment_5_admin_auth.md](assessments/assessment_5_admin_auth.md)

| Question | Topic | Where Implemented |
| :--- | :--- | :--- |
| Q1 | Superuser Creation (`createsuperuser` steps) | Assessment 5 doc & Setup below |
| Q2 | Basic Model Registration (`admin.site.register(Book)`) | `myapp/admin.py` |
| Q3 | Admin UI Customization (`BookAdmin`: `list_display`, `search_fields`, `list_filter`) | `myapp/admin.py` |
| Q4 | View Authorization Guards (`@login_required` FBV & `LoginRequiredMixin` CBV) | `myapp/views.py` (`protected_dashboard`, `BookCreateView`), `templates/registration/login.html` |

---

## Project Structure

```text
python-django-advance/
├── manage.py
├── requirements.txt
├── README.md
├── assessments/
│   ├── assessment_1_project_setup_routing.md
│   ├── assessment_2_models_migrations_orm.md
│   ├── assessment_3_views_forms_cbvs.md
│   ├── assessment_4_templates_static_files.md
│   └── assessment_5_admin_auth.md
├── myproject/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── myapp/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── orm_queries.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   │   └── __init__.py
│   └── templatetags/
│       ├── __init__.py
│       └── custom_filters.py
├── static/
│   └── css/
│       └── style.css
└── templates/
    ├── base.html
    ├── home.html
    ├── 404.html
    ├── 500.html
    ├── myapp/
    │   ├── book_form.html
    │   ├── book_list.html
    │   ├── protected.html
    │   └── student_list.html
    └── registration/
        └── login.html
```

---

## How to Run Locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# macOS / Linux:
# source venv/bin/activate

# 2. Install Django
pip install -r requirements.txt

# 3. Generate and apply database migrations (Assessment 2, Q2)
python manage.py makemigrations
python manage.py migrate

# 4. Create an admin superuser (Assessment 5, Q1)
python manage.py createsuperuser

# 5. Run automated tests covering all 5 assessments
python manage.py test

# 6. Start the development server
python manage.py runserver
```

### Key URLs
- `/` — Home dashboard linking all assessments
- `/hello/` — Assessment 1, Q1 basic `HttpResponse`
- `/students/42/` — Assessment 1, Q2 dynamic `<int:student_id>` route
- `/students/` — Assessment 2, Q3 & Q4 ORM filters & `Avg` aggregation
- `/books/fbv/` — Assessment 3, Q1 FBV `book_list`
- `/books/` — Assessment 3, Q2 & Q4 CBV `BookListView` with `get_context_data()`
- `/books/create/` — Assessment 3, Q3 & Assessment 5, Q4 `BookCreateView` (`LoginRequiredMixin`)
- `/protected/` — Assessment 5, Q4 `@login_required` FBV
- `/accounts/login/` — Sign-in page
- `/admin/` — Assessment 5, Q1–Q3 Django Admin
