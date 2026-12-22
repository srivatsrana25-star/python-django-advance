"""
Django Admin configuration for myapp.

Topics covered:
- Assessment 5, Q2: Basic Model Registration using admin.site.register(Book).
- Assessment 5, Q3: Admin UI Customization with ModelAdmin
  (list_display, search_fields, list_filter).
"""

from django.contrib import admin

from .models import Book, Course, Student

# ---------------------------------------------------------------------------
# Assessment 5 - Question 2: Basic Model Registration
# ---------------------------------------------------------------------------
# Baseline registration for CRUD access in Django Admin:
#   admin.site.register(Book)
#
# Note: A model can only be registered once in Django Admin. Below in Q3 we
# pass the custom BookAdmin class to admin.site.register(Book, BookAdmin) so
# Book gets both full CRUD access AND customized UI columns, search, and filters.

# ---------------------------------------------------------------------------
# Assessment 5 - Question 3: Admin UI Customization
# ---------------------------------------------------------------------------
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


class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'created_at')
    search_fields = ('code', 'name')


class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'course', 'enrolled_at')
    search_fields = ('name', 'email', 'course__name')
    list_filter = ('course', 'age')


admin.site.register(Book, BookAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Student, StudentAdmin)
