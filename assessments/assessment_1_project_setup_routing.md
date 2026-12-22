# Assessment 1: Project Setup, Architecture & Routing

## Question 1: Project Initialization & Registration

**Requirement:** Create a Django project and an app named `myapp`, register `myapp` in `settings.py`, and configure a basic route in `urls.py` that maps an HTTP GET request to a view returning an `HttpResponse`.

### CLI Commands
```bash
django-admin startproject myproject .
python manage.py startapp myapp
```

### App Registration (`myproject/settings.py`)
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'myapp',
]
```

### View (`myapp/views.py`)
```python
from django.http import HttpResponse

def hello_view(request):
    return HttpResponse('Hello! Django project and myapp are configured successfully.')
```

### URL Configuration (`myproject/urls.py` & `myapp/urls.py`)
```python
# myproject/urls.py
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('myapp.urls')),
]

# myapp/urls.py
urlpatterns = [
    path('hello/', views.hello_view, name='hello'),
]
```

---

## Question 2: Dynamic URL Routing

**Requirement:** Define a URL pattern in `urls.py` that accepts a dynamic integer parameter (e.g., `<int:student_id>/`), and write a view function that extracts this argument and returns it within an HTTP response message.

### URL Pattern (`myapp/urls.py`)
```python
path('students/<int:student_id>/', views.student_detail, name='student_detail'),
```

### View Function (`myapp/views.py`)
```python
def student_detail(request, student_id):
    return HttpResponse(f'Student Detail Page — Extracted Student ID: {student_id}')
```

Visiting `/students/42/` returns:
```
Student Detail Page — Extracted Student ID: 42
```

---

## Question 3: Environment Settings & Security Flags

**Requirement:** Configure `ALLOWED_HOSTS` in `settings.py` for local and production hosts, and explain the architectural implications of setting `DEBUG = False` in a deployed application.

### Configuration (`myproject/settings.py`)
```python
DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() == 'true'

_env_hosts = os.environ.get('DJANGO_ALLOWED_HOSTS', '')
ALLOWED_HOSTS = (
    [host.strip() for host in _env_hosts.split(',') if host.strip()]
    if _env_hosts
    else [
        'localhost',
        '127.0.0.1',
        'example.com',
        'www.example.com',
    ]
)
```

### Architectural Implications of `DEBUG = False` in Production
1. **Security & Information Hiding:** Disables Django's detailed yellow debug error pages, preventing exposure of stack traces, local variables, installed packages, database credentials, and `settings.py` values to end users.
2. **Strict Host Header Validation:** Django enforces `ALLOWED_HOSTS` strictly and rejects unrecognized `Host` headers with `400 Bad Request`, mitigating HTTP Host header injection and cache poisoning attacks.
3. **Static & Media File Serving:** Django stops automatically serving static/media files in `runserver`. Production architectures must offload them to a reverse proxy (Nginx/Apache), CDN, object storage (S3), or middleware like WhiteNoise after running `python manage.py collectstatic`.
4. **Custom Error Handling & Logging:** Unhandled errors render custom `404.html` and `500.html` templates instead of tracebacks, and errors should be captured via `LOGGING` handlers, monitoring tools (e.g., Sentry), or `ADMINS` email alerts.
5. **Memory & Performance:** Django stops recording every SQL query in `django.db.connection.queries`, reducing memory overhead in long-running worker processes.
6. **Hardened Security Settings:** Production deployments with `DEBUG = False` typically enable `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_CONTENT_TYPE_NOSNIFF`, `X_FRAME_OPTIONS = 'DENY'`, and HSTS (`SECURE_HSTS_SECONDS`).
