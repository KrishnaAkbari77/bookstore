from django.shortcuts import get_object_or_404, render
from .models import Book
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BookForm
from .models import Book

from django.core.cache import cache
from django.http import JsonResponse
from .models import Book

def cached_books(request):
    # 1. Read from Redis, or query the database and save for 5 minutes
    books = cache.get_or_set("book_list", lambda: list(Book.objects.values()), 300)
    # 2. Send as JSON
    return JsonResponse({"books": books})

def home(request):
    books = Book.objects.select_related("category").order_by("title")
    search = request.GET.get("q", "")
    if search:
        books = books.filter(title__icontains=search)
    return render(request, "books/home.html", {"books": books, "search": search})

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, "books/detail.html", {"book": book})

def book_api(request):
    category = request.GET.get("category", "Tech")
    books = Book.objects.select_related("category").filter(
        category__name=category, stock__gt=0
    ).order_by("price")[:20]

    data = [{"title": b.title, "price": b.price, "category": b.category.name} for b in books]
    return JsonResponse({"books": data})

@login_required
@permission_required("books.add_book", raise_exception=True)
def add_book(request):
    # 1. Use the sent data, or start empty
    form = BookForm(request.POST or None)
    # 2. Save only correct data
    if form.is_valid():
        book = form.save()
        return redirect("books:detail", book.id)
    # 3. Show the form, with errors if any
    return render(request, "books/book_form.html", {"form": form})

@login_required
@permission_required("books.change_book", raise_exception=True)
def edit_book(request, book_id):
    # 1. Find the book and fill the form with it
    book = get_object_or_404(Book, id=book_id)
    form = BookForm(request.POST or None, instance=book)
    # 2. Save the changes
    if form.is_valid():
        form.save()
        return redirect("books:detail", book.id)
    # 3. Show the form
    return render(request, "books/book_form.html", {"form": form})