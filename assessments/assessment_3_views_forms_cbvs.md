# Assessment 3: Views, Forms & Class-Based Views (CBVs)

## Question 1: Function-Based Views (FBV)

**Requirement:** Implement a `book_list` Function-Based View that queries all `Book` records from the database and renders them through a specified HTML template.

### Implementation (`myapp/views.py`)
```python
def book_list(request):
    books = Book.objects.all()
    context = {
        'page_title': 'Book Catalog (FBV)',
        'view_type': 'Function-Based View (FBV)',
        'books': books,
        'total_books': books.count(),
        'available_books': books.filter(available=True).count(),
    }
    return render(request, 'myapp/book_list.html', context)
```
Mapped to `/books/fbv/` in `myapp/urls.py`.

---

## Question 2: Generic ListView Conversion

**Requirement:** Refactor the `book_list` FBV into a Class-Based View named `BookListView` using Django's generic `ListView`.

### Implementation (`myapp/views.py`)
```python
class BookListView(ListView):
    model = Book
    template_name = 'myapp/book_list.html'
    context_object_name = 'books'
    ordering = ['-published_date', 'title']
```
Mapped to `/books/` using `views.BookListView.as_view()` in `myapp/urls.py`.

---

## Question 3: Form Creation & Redirects

**Requirement:** Build a `BookCreateView` utilizing generic `CreateView`. Specify the target model, required fields, template path, and use `reverse_lazy` to set the `success_url` upon successful form submission.

### Implementation (`myapp/views.py`)
```python
class BookCreateView(LoginRequiredMixin, CreateView):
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
```

- **Why `reverse_lazy` instead of `reverse`?** Class attributes are evaluated at module import time, before Django has finished loading the URL configuration. `reverse_lazy` defers URL resolution until the view actually needs the redirect URL.
- **Note:** `BookCreateView` also includes `LoginRequiredMixin` (Assessment 5, Question 4).
- An optional `BookForm(forms.ModelForm)` is also included in `myapp/forms.py` as a reference for widget customization.

---

## Question 4: Context Customization

**Requirement:** Override the `get_context_data()` method in a Class-Based View to pass additional dynamic data (such as a total count of items) alongside the main QuerySet to the template.

### Implementation (`myapp/views.py`)
```python
class BookListView(ListView):
    ...

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        queryset = self.get_queryset()
        context['page_title'] = 'Book Catalog (CBV ListView)'
        context['view_type'] = 'Class-Based View (Generic ListView)'
        context['total_books'] = queryset.count()
        context['available_books'] = queryset.filter(available=True).count()
        return context
```

`templates/myapp/book_list.html` renders `{{ total_books }}` and `{{ available_books }}` directly above the catalog table.
