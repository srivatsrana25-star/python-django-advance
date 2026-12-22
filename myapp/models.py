"""
Models for myapp.

Topics covered:
- Assessment 2, Q1: Course and Student models with unique email and ForeignKey.
- Assessment 3 & Assessment 5: Book model used across FBVs, CBVs, Forms, and Admin.
"""

from django.db import models


# ---------------------------------------------------------------------------
# Assessment 2 - Question 1: Schema Definition & Relationships
# ---------------------------------------------------------------------------
class Course(models.Model):
    """Represents an academic course that students can enroll in."""

    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f'{self.code} - {self.name}'


class Student(models.Model):
    """
    Represents a student enrolled in a Course.

    Uses on_delete=models.CASCADE so that deleting a Course also removes
    its enrolled Student records cleanly (other valid options include
    models.PROTECT to prevent deletion or models.SET_NULL with null=True).
    """

    name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students',
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.email})'


# ---------------------------------------------------------------------------
# Assessment 3 (Views, Forms, CBVs) & Assessment 5 (Admin Panel)
# ---------------------------------------------------------------------------
class Book(models.Model):
    """Represents a book record for FBV, CBV, CreateView, and Admin exercises."""

    GENRE_CHOICES = [
        ('fiction', 'Fiction'),
        ('non_fiction', 'Non-Fiction'),
        ('technology', 'Technology'),
        ('science', 'Science'),
        ('history', 'History'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20, unique=True)
    published_date = models.DateField()
    genre = models.CharField(
        max_length=30,
        choices=GENRE_CHOICES,
        default='technology',
    )
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    available = models.BooleanField(default=True)
    summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_date', 'title']

    def __str__(self):
        return f'{self.title} by {self.author}'
