# Assessment 5: Admin Panel Administration & Auth

## Question 1: Superuser Creation

**Requirement:** Demonstrate the command line steps to create a Django administrative superuser.

### Interactive CLI Steps
```bash
# 1. Ensure database tables exist first
python manage.py migrate

# 2. Create the administrative superuser
python manage.py createsuperuser
```
Follow the prompts:
```text
Username: admin
Email address: admin@example.com
Password: ********
Password (again): ********
Superuser created successfully.
```

### Optional Non-Interactive Creation (CI / Scripting)
```bash
DJANGO_SUPERUSER_USERNAME=admin \
DJANGO_SUPERUSER_EMAIL=admin@example.com \
DJANGO_SUPERUSER_PASSWORD=StrongPassword123! \
python manage.py createsuperuser --noinput
```

Then start the server (`python manage.py runserver`) and sign in at `http://127.0.0.1:8000/admin/`.

---

## Question 2: Basic Model Registration

**Requirement:** Register the `Book` model in `admin.py` using `admin.site.register(Book)` so that authorized admins can perform CRUD operations.

### Baseline Registration (`myapp/admin.py`)
```python
from django.contrib import admin
from .models import Book

admin.site.register(Book)
```

*(Note: A model can only be registered once. In `myapp/admin.py`, Q3 upgrades this registration to `admin.site.register(Book, BookAdmin)` so the custom `ModelAdmin` is active without triggering `AlreadyRegistered`.)*

---

## Question 3: Admin UI Customization

**Requirement:** Create a custom `ModelAdmin` class for the `Book` model that specifies `list_display` columns, adds search capabilities with `search_fields`, and provides filter options with `list_filter`.

### Implementation (`myapp/admin.py`)
```python
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'isbn',
        'genre',
        'price',
        'available',
        'published_date',
    )
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('available', 'genre', 'published_date')
    ordering = ('-published_date', 'title')
    list_per_page = 20

admin.site.register(Book, BookAdmin)
```

`CourseAdmin` and `StudentAdmin` are also registered for managing Assessment 2 models.

---

## Question 4: View Authorization Guards

**Requirement:** Apply the `@login_required` decorator to an FBV (or `LoginRequiredMixin` to a CBV) to prevent unauthenticated users from accessing protected endpoints.

### FBV Protection with `@login_required` (`myapp/views.py`)
```python
from django.contrib.auth.decorators import login_required

@login_required
def protected_dashboard(request):
    ...
```

### CBV Protection with `LoginRequiredMixin` (`myapp/views.py`)
```python
from django.contrib.auth.mixins import LoginRequiredMixin

class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    ...
```

### Auth Settings & Routes
- `myproject/settings.py` defines `LOGIN_URL = 'login'`, `LOGIN_REDIRECT_URL = 'myapp:book_list_cbv'`, and `LOGOUT_REDIRECT_URL = 'myapp:home'`.
- `myproject/urls.py` includes `path('accounts/', include('django.contrib.auth.urls'))`.
- `templates/registration/login.html` provides the styled sign-in form.
- `templates/base.html` uses a POST `<form>` with `{% csrf_token %}` for logout (required in Django 5.x).
