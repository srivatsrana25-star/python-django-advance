"""
Root URL configuration for myproject.

Topics covered:
- Assessment 1, Q1 & Q2: Includes myapp.urls for basic and dynamic routes.
- Assessment 5, Q1-Q3: Exposes Django Admin panel at /admin/.
- Assessment 5, Q4: Exposes Django Auth URLs at /accounts/ (login, logout, etc.).
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('myapp.urls')),
]
