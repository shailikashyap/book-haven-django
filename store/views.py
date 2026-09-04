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

def category_view(request, category_name):
    books = Book.objects.filter(category__icontains=category_name)
    return render(request, 'category.html', {'books': books, 'category': category_name})

def register_view(request):
    return render(request, 'register.html')

def login_view(request):
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def buy_now(request, book_id):
    cart = request.session.get('cart', {})
    if isinstance(cart, list):
        cart = {}
    cart[str(book_id)] = cart.get(str(book_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')

def add_to_cart(request, book_id):
    return buy_now(request, book_id)

def cart_view(request):
    cart_data = request.session.get('cart', {})
    if isinstance(cart_data, list):
        new_cart = {}
        for bid in cart_data:
            new_cart[str(bid)] = new_cart.get(str(bid), 0) + 1
        cart_data = new_cart
    cart_items = []
    total = 0
    for book_id, qty in cart_data.items():
        try:
            book = Book.objects.get(id=int(book_id))
            cart_items.append({'book': book, 'quantity': qty, 'subtotal': book.price * qty})
            total += book.price * qty
        except:
            continue
    request.session['cart'] = cart_data
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})

def remove_from_cart(request, book_id):
    cart = request.session.get('cart', {})
    if isinstance(cart, dict):
        cart.pop(str(book_id), None)
    request.session['cart'] = cart
    return redirect('cart')

def clear_cart(request):
    request.session['cart'] = {}
    return redirect('cart')
def checkout(request):
    cart_data = request.session.get('cart', {})
    if not cart_data:
        return redirect('cart')
    # yahan order save kar sakte ho, abhi bas cart khali kar rahe hain
    request.session['cart'] = {}
    return render(request, 'order_success.html')

def order_success(request):
    return render(request, 'order_success.html')