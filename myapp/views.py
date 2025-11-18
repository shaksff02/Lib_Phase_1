from django.shortcuts import render
from .models import Book

def book_list(request):
    books = Book.objects.all()
    context = {
        'books': books,
        'total_books': books.count(),
        'available_books': sum(1 for book in books if book.quantity > 0),
    }
    return render(request, 'myapp/book_list.html', context)
