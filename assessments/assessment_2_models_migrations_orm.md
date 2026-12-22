# Assessment 2: Models, Migrations & Django ORM

## Question 1: Schema Definition & Relationships

**Requirement:** Define a `Course` model and a `Student` model. The `Student` model must include fields for `name`, `age`, `email` (enforcing uniqueness), and a `ForeignKey` relationship pointing to `Course` with appropriate deletion behavior.

### Implementation (`myapp/models.py`)
```python
class Course(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.code} - {self.name}'


class Student(models.Model):
    name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students',
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} ({self.email})'
```

- `email = models.EmailField(unique=True)` enforces uniqueness at both the form/validation and database constraint levels.
- `on_delete=models.CASCADE` removes dependent student records when their referenced course is deleted (alternatives: `models.PROTECT` to block deletion, `models.SET_NULL` with `null=True` to keep student records unassigned).

---

## Question 2: Migration Lifecycle

**Requirement:** Execute the command sequence required to generate migration files (`makemigrations`) and apply them to synchronize your database schema (`migrate`).

### Command Sequence
```bash
# 1. Inspect changes and generate migration files under myapp/migrations/
python manage.py makemigrations

# 2. (Optional) Preview the generated SQL statements
python manage.py sqlmigrate myapp 0001

# 3. Apply pending migrations to synchronize the database schema
python manage.py migrate

# 4. (Optional) Verify migration status
python manage.py showmigrations
```

---

## Question 3: Complex QuerySet Filtering

**Requirement:** Write ORM queries to fetch all students aged 18 or older using `filter(age__gte=18)` or `Q` objects for complex OR/AND conditions.

### Implementation (`myapp/orm_queries.py`)
```python
from django.db.models import Q
from .models import Student

# Basic lookup: age >= 18
adult_students = Student.objects.filter(age__gte=18)

# Complex OR condition: age >= 18 OR enrolled in a Python course
or_students = Student.objects.filter(
    Q(age__gte=18) | Q(course__name__icontains='Python')
)

# Complex AND condition: age >= 18 AND email ends with @example.com
and_students = Student.objects.filter(
    Q(age__gte=18) & Q(email__iendswith='@example.com')
)

# AND + NOT condition: age >= 18 AND NOT in course CS101
excluded_students = Student.objects.filter(
    Q(age__gte=18) & ~Q(course__code='CS101')
)
```

---

## Question 4: Aggregations & Calculations

**Requirement:** Construct a QuerySet using `aggregate()` to calculate the average age of all registered students in the database.

### Implementation (`myapp/orm_queries.py`)
```python
from django.db.models import Avg, Count, Max, Min
from .models import Student

result = Student.objects.aggregate(average_age=Avg('age'))
average_age = result['average_age'] or 0

# Extended statistics
stats = Student.objects.aggregate(
    average_age=Avg('age'),
    total_students=Count('id'),
    min_age=Min('age'),
    max_age=Max('age'),
)
```

You can also view these queries live at `/students/` (`myapp/views.py` -> `student_list_view`).
