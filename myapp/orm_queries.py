"""
Reusable Django ORM query functions demonstrating Assessment 2 questions.

Topics covered:
- Assessment 2, Q3: Complex QuerySet filtering using filter() and Q objects.
- Assessment 2, Q4: Aggregations & calculations using aggregate(Avg(...)).

Run inside Django shell:
    python manage.py shell
    >>> from myapp.orm_queries import *
"""

from django.db.models import Avg, Count, Max, Min, Q

from .models import Student


# ---------------------------------------------------------------------------
# Assessment 2 - Question 3: Complex QuerySet Filtering
# ---------------------------------------------------------------------------
def get_adult_students():
    """Fetch all students aged 18 or older using field lookup age__gte=18."""
    return Student.objects.filter(age__gte=18)


def get_students_by_or_condition(course_name='Python'):
    """Fetch students aged 18+ OR enrolled in the specified course."""
    return Student.objects.filter(
        Q(age__gte=18) | Q(course__name__icontains=course_name)
    )


def get_students_by_and_condition(email_domain='@example.com'):
    """Fetch students aged 18+ AND whose email ends with the given domain."""
    return Student.objects.filter(
        Q(age__gte=18) & Q(email__iendswith=email_domain)
    )


def get_adult_students_excluding_course(course_code='CS101'):
    """Fetch students aged 18+ AND NOT enrolled in the excluded course."""
    return Student.objects.filter(
        Q(age__gte=18) & ~Q(course__code=course_code)
    )


# ---------------------------------------------------------------------------
# Assessment 2 - Question 4: Aggregations & Calculations
# ---------------------------------------------------------------------------
def get_average_student_age():
    """Return the average age of all registered students (0 if no records)."""
    result = Student.objects.aggregate(average_age=Avg('age'))
    return result['average_age'] or 0


def get_student_age_stats():
    """Return comprehensive age statistics for all registered students."""
    return Student.objects.aggregate(
        average_age=Avg('age'),
        total_students=Count('id'),
        min_age=Min('age'),
        max_age=Max('age'),
    )
