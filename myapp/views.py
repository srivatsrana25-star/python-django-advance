"""
Views for myapp.

Topics covered:
- Assessment 1, Q1: Basic HTTP GET view returning HttpResponse (hello_view).
- Assessment 1, Q2: Dynamic URL routing view extracting <int:student_id> (student_detail).
- Assessment 2, Q3 & Q4: ORM filtering (filter / Q) and aggregation (Avg) demo view.
- Assessment 3, Q1: Function-Based View book_list querying all Book records.
- Assessment 3, Q2: Generic ListView conversion (BookListView).
- Assessment 3, Q3: Generic CreateView (BookCreateView) using reverse_lazy.
- Assessment 3, Q4: Context customization overriding get_context_data().
- Assessment 5, Q4: @login_required decorator on FBV & LoginRequiredMixin on CBV.
"""

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Book, Student
from .orm_queries import (
    get_adult_students,
    get_average_student_age,
    get_student_age_stats,
    get_students_by_or_condition,
)


# ---------------------------------------------------------------------------
# Home Dashboard (Topic-wise navigation across all 5 Assessments)
# ---------------------------------------------------------------------------
def home_view(request):
    """Render the home page listing links to all assessment topics."""
    context = {
        'page_title': 'Python Django Advance Assessments',
        'book_count': Book.objects.count(),
        'student_count': Student.objects.count(),
    }
    return render(request, 'home.html', context)


# ---------------------------------------------------------------------------
# Assessment 1 - Question 1: Project Initialization & Basic Route
# ---------------------------------------------------------------------------
def hello_view(request):
    """Basic HTTP GET view returning a plain HttpResponse."""
    return HttpResponse('Hello! Django project and myapp are configured successfully.')


# ---------------------------------------------------------------------------
# Assessment 1 - Question 2: Dynamic URL Routing
# ---------------------------------------------------------------------------
def student_detail(request, student_id):
    """Extract dynamic integer parameter student_id and return it in HttpResponse."""
    return HttpResponse(f'Student Detail Page — Extracted Student ID: {student_id}')


# ---------------------------------------------------------------------------
# Assessment 2 - Questions 3 & 4: ORM Filtering & Aggregation Showcase View
# ---------------------------------------------------------------------------
def student_list_view(request):
    """Display students with filter(age__gte=18), Q-object queries, and aggregate(Avg)."""
    all_students = Student.objects.select_related('course').all()
    adult_students = get_adult_students().select_related('course')
    or_filtered_students = get_students_by_or_condition('Python').select_related('course')
    age_stats = get_student_age_stats()

    context = {
        'page_title': 'Students & ORM Queries',
        'students': all_students,
        'adult_students': adult_students,
        'or_filtered_students': or_filtered_students,
        'average_age': get_average_student_age(),
        'age_stats': age_stats,
    }
    return render(request, 'myapp/student_list.html', context)


# ---------------------------------------------------------------------------
# Assessment 3 - Question 1: Function-Based View (FBV)
# ---------------------------------------------------------------------------
def book_list(request):
    """FBV querying all Book records and rendering them through an HTML template."""
    books = Book.objects.all()
    context = {
        'page_title': 'Book Catalog (FBV)',
        'view_type': 'Function-Based View (FBV)',
        'books': books,
        'total_books': books.count(),
        'available_books': books.filter(available=True).count(),
    }
    return render(request, 'myapp/book_list.html', context)


# ---------------------------------------------------------------------------
# Assessment 3 - Questions 2 & 4: Generic ListView + Context Customization
# ---------------------------------------------------------------------------
class BookListView(ListView):
    """Refactored Class-Based View version of book_list using Django's ListView."""

    model = Book
    template_name = 'myapp/book_list.html'
    context_object_name = 'books'
    ordering = ['-published_date', 'title']

    def get_context_data(self, **kwargs):
        """Override to inject dynamic summary data alongside the main QuerySet."""
        context = super().get_context_data(**kwargs)
        queryset = self.get_queryset()
        context['page_title'] = 'Book Catalog (CBV ListView)'
        context['view_type'] = 'Class-Based View (Generic ListView)'
        context['total_books'] = queryset.count()
        context['available_books'] = queryset.filter(available=True).count()
        return context


# ---------------------------------------------------------------------------
# Assessment 3 - Question 3 & Assessment 5 - Question 4:
# Generic CreateView with reverse_lazy + LoginRequiredMixin Guard
# ---------------------------------------------------------------------------
class BookCreateView(LoginRequiredMixin, CreateView):
    """Protected CreateView to add a new Book record and redirect on success."""

    model = Book
    fields = [
        'title',
        'author',
        'isbn',
        'published_date',
        'genre',
        'price',
        'available',
        'summary',
    ]
    template_name = 'myapp/book_form.html'
    success_url = reverse_lazy('myapp:book_list_cbv')


# ---------------------------------------------------------------------------
# Assessment 5 - Question 4: FBV Protected by @login_required Decorator
# ---------------------------------------------------------------------------
@login_required
def protected_dashboard(request):
    """Protected FBV accessible only to authenticated users."""
    context = {
        'page_title': 'Protected Dashboard',
        'total_books': Book.objects.count(),
        'total_students': Student.objects.count(),
        'average_age': get_average_student_age(),
    }
    return render(request, 'myapp/protected.html', context)
