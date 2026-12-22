"""
URL patterns for myapp.

Topics covered:
- Assessment 1, Q1: Basic route ('hello/').
- Assessment 1, Q2: Dynamic integer route ('students/<int:student_id>/').
- Assessment 2, Q3 & Q4: ORM queries view ('students/').
- Assessment 3, Q1: FBV route ('books/fbv/').
- Assessment 3, Q2 & Q4: CBV ListView route ('books/').
- Assessment 3, Q3: CBV CreateView route ('books/create/').
- Assessment 5, Q4: @login_required protected FBV route ('protected/').
"""

from django.urls import path

from . import views

app_name = 'myapp'

urlpatterns = [
    # Home overview
    path('', views.home_view, name='home'),

    # Assessment 1: Basic & Dynamic URL Routing
    path('hello/', views.hello_view, name='hello'),
    path('students/<int:student_id>/', views.student_detail, name='student_detail'),

    # Assessment 2: Models & ORM Showcase
    path('students/', views.student_list_view, name='student_list'),

    # Assessment 3: FBVs & Generic CBVs
    path('books/fbv/', views.book_list, name='book_list_fbv'),
    path('books/', views.BookListView.as_view(), name='book_list_cbv'),
    path('books/create/', views.BookCreateView.as_view(), name='book_create'),

    # Assessment 5: Auth-Protected Endpoint
    path('protected/', views.protected_dashboard, name='protected_dashboard'),
]
