from django.shortcuts import render, redirect
from django.contrib.auth import logout
from .models import Book
from django.db.models import Q

def home(request):
    books = Book.objects.all().order_by('-id')[:8]
    return render(request, 'index.html', {'books': books})

def search(request):
    q = request.GET.get('q', '').strip()
    books = Book.objects.all()
    if q:
        books = books.filter(Q(title__icontains=q) | Q(author__icontains=q) | Q(category__icontains=q))
    return render(request, 'search.html', {'books': books, 'query': q})

def fiction(request):
    books = Book.objects.filter(category__icontains='fiction')
    return render(request, 'search.html', {'books': books, 'query': 'Fiction'})

def add_to_cart(request, book_id):
    cart = request.session.get('cart', [])
    if book_id not in cart:
        cart.append(book_id)
    request.session['cart'] = cart
    return redirect('cart')

def buy_now(request, book_id):
    cart = request.session.get('cart', [])
    if book_id not in cart:
        cart.append(book_id)
    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    cart_ids = request.session.get('cart', [])
    books = Book.objects.filter(id__in=cart_ids)
    total = sum([b.price for b in books])
    return render(request, 'cart.html', {'books': books, 'total': total})

def remove_from_cart(request, book_id):
    cart = request.session.get('cart', [])
    if book_id in cart:
        cart.remove(book_id)
    request.session['cart'] = cart
    return redirect('cart')

def clear_cart(request):
    request.session['cart'] = []
    return redirect('cart')

def register_view(request):
    return render(request, 'register.html')

def login_view(request):
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')