"""
Test suite covering Assessments 1 through 5.

Run with:
    python manage.py test
"""

from datetime import date
from decimal import Decimal

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from .admin import BookAdmin
from .models import Book, Course, Student
from .orm_queries import (
    get_adult_students,
    get_adult_students_excluding_course,
    get_average_student_age,
    get_students_by_and_condition,
    get_students_by_or_condition,
)
from .templatetags.custom_filters import currency, format_date, truncate_words

User = get_user_model()


class Assessment1RoutingTests(TestCase):
    def test_hello_route_returns_http_response(self):
        response = self.client.get(reverse('myapp:hello'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello!')

    def test_dynamic_student_id_route(self):
        response = self.client.get(reverse('myapp:student_detail', args=[42]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '42')


class Assessment2ModelsAndORMTests(TestCase):
    def setUp(self):
        self.course_py = Course.objects.create(name='Python Backend', code='PY101')
        self.course_cs = Course.objects.create(name='Computer Science', code='CS101')
        self.alice = Student.objects.create(
            name='Alice', age=20, email='alice@example.com', course=self.course_py
        )
        self.bob = Student.objects.create(
            name='Bob', age=16, email='bob@example.org', course=self.course_cs
        )
        self.charlie = Student.objects.create(
            name='Charlie', age=22, email='charlie@example.com', course=self.course_cs
        )

    def test_student_email_uniqueness(self):
        with self.assertRaises(IntegrityError):
            Student.objects.create(
                name='Duplicate',
                age=19,
                email='alice@example.com',
                course=self.course_py,
            )

    def test_course_cascade_delete(self):
        self.course_py.delete()
        self.assertFalse(Student.objects.filter(email='alice@example.com').exists())
        self.assertEqual(Student.objects.count(), 2)

    def test_filter_and_q_object_queries(self):
        self.assertEqual(set(get_adult_students()), {self.alice, self.charlie})
        self.assertEqual(set(get_students_by_or_condition('Python')), {self.alice, self.charlie})
        self.assertEqual(set(get_students_by_and_condition('@example.com')), {self.alice, self.charlie})
        self.assertEqual(set(get_adult_students_excluding_course('CS101')), {self.alice})

    def test_average_age_aggregation(self):
        expected_avg = (20 + 16 + 22) / 3
        self.assertAlmostEqual(get_average_student_age(), expected_avg, places=2)


class Assessment3ViewsAndCBVTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='secretpassword123')
        self.book = Book.objects.create(
            title='Django Unleashed',
            author='Andrew Pinkham',
            isbn='9780321985071',
            published_date=date(2015, 11, 13),
            genre='technology',
            price=Decimal('999.00'),
            available=True,
            summary='Comprehensive guide to building robust web applications with Django framework.',
        )

    def test_book_list_fbv(self):
        response = self.client.get(reverse('myapp:book_list_fbv'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Django Unleashed')
        self.assertContains(response, 'Function-Based View (FBV)')

    def test_book_list_cbv_context_data(self):
        response = self.client.get(reverse('myapp:book_list_cbv'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_books'], 1)
        self.assertEqual(response.context['available_books'], 1)
        self.assertContains(response, 'Class-Based View (Generic ListView)')

    def test_book_create_view_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse('myapp:book_create'),
            data={
                'title': 'Two Scoops of Django',
                'author': 'Daniel Roy Greenfeld',
                'isbn': '9780981467344',
                'published_date': '2020-05-01',
                'genre': 'technology',
                'price': '1200.00',
                'available': 'on',
                'summary': 'Best practices for Django.',
            },
        )
        self.assertRedirects(response, reverse('myapp:book_list_cbv'))
        self.assertEqual(Book.objects.count(), 2)


class Assessment4TemplateFilterTests(TestCase):
    def test_truncate_words_filter(self):
        self.assertEqual(truncate_words('one two three four five', 3), 'one two three...')
        self.assertEqual(truncate_words('short text', 5), 'short text')
        self.assertEqual(truncate_words('', 5), '')

    def test_format_date_filter(self):
        self.assertEqual(format_date(date(2026, 12, 22)), '22 Dec 2026')

    def test_currency_filter(self):
        self.assertEqual(currency(Decimal('999.5')), '₹999.50')


class Assessment5AdminAndAuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='adminuser', password='secretpassword123')

    def test_book_registered_with_custom_admin(self):
        self.assertIn(Book, admin.site._registry)
        model_admin = admin.site._registry[Book]
        self.assertIsInstance(model_admin, BookAdmin)
        self.assertIn('title', model_admin.list_display)
        self.assertIn('author', model_admin.search_fields)
        self.assertIn('available', model_admin.list_filter)

    def test_login_required_fbv_redirects_anonymous(self):
        response = self.client.get(reverse('myapp:protected_dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_login_required_fbv_allows_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('myapp:protected_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'adminuser')

    def test_login_required_mixin_cbv_redirects_anonymous(self):
        response = self.client.get(reverse('myapp:book_create'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)
