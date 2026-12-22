"""
Optional ModelForm definition for Book (Assessment 3 companion example).

Note: BookCreateView in views.py explicitly specifies `model` and `fields`
to match Assessment 3, Question 3 directly. This form class is provided as
a clean reference for customizing widgets or validation when needed.
"""

from django import forms

from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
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
        widgets = {
            'published_date': forms.DateInput(attrs={'type': 'date'}),
            'summary': forms.Textarea(attrs={'rows': 4}),
        }
