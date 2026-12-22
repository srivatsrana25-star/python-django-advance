# Assessment 4: Templates & Static Files

## Question 1: Layout & Template Inheritance

**Requirement:** Construct a `base.html` template defining reusable `{% block %}` regions, and create a child template that extends it using `{% extends 'base.html' %}`.

### Base Layout (`templates/base.html`)
Defines reusable blocks:
- `{% block title %}`
- `{% block extra_css %}`
- `{% block content %}`
- `{% block extra_js %}`

### Child Templates
`templates/home.html`, `templates/myapp/book_list.html`, `templates/myapp/book_form.html`, `templates/myapp/student_list.html`, `templates/myapp/protected.html`, and `templates/registration/login.html` all inherit from `base.html`:
```html
{% extends 'base.html' %}

{% block title %}{{ page_title }} | Django Advance{% endblock %}

{% block content %}
    ...
{% endblock %}
```

---

## Question 2: Dynamic Template Logic

**Requirement:** Write HTML template code that uses `{% for %}` to loop through a list of items and applies conditional rendering using `{% if %}` tags.

### Example (`templates/myapp/book_list.html`)
```html
{% if total_books > 0 %}
    {% for book in books %}
        <tr>
            <td>{{ book.title }}</td>
            <td>
                {% if book.available %}
                    <span class="badge badge-success">Available</span>
                {% else %}
                    <span class="badge badge-danger">Out of Stock</span>
                {% endif %}
            </td>
        </tr>
    {% empty %}
        <tr><td colspan="2">No books found.</td></tr>
    {% endfor %}
{% else %}
    <p>No books in the catalog yet.</p>
{% endif %}
```

---

## Question 3: Static File Asset Linking

**Requirement:** Configure static directory pathways in `settings.py`. Use `{% load static %}` and `{% static 'css/style.css' %}` within a template to link external stylesheet assets.

### Settings (`myproject/settings.py`)
```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

### Template (`templates/base.html`)
```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

The stylesheet is located at `static/css/style.css`.

---

## Question 4: Custom Template Filters

**Requirement:** Create a custom template filter (e.g., `truncate_words` or a date formatter) inside a `templatetags/` package and load it for use within a view template.

### Package Structure
```
myapp/
└── templatetags/
    ├── __init__.py
    └── custom_filters.py
```

### Filters (`myapp/templatetags/custom_filters.py`)
- `truncate_words(value, max_words=10)` — truncates text to `max_words` words with `...`.
- `format_date(value, fmt='%d %b %Y')` — formats `date`/`datetime` values.
- `currency(value, symbol='₹')` — formats numeric prices.

### Usage (`templates/myapp/book_list.html`)
```html
{% load custom_filters %}

<td>{{ book.published_date|format_date }}</td>
<td>{{ book.price|currency }}</td>
<td>{{ book.summary|truncate_words:10 }}</td>
```
