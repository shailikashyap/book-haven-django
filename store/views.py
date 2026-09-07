from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Book, Order, OrderItem

# Home, Search, Category, Book Detail - (aapke purane wale rehne do)
def home(request):
    books = Book.objects.all()[:8]
    return render(request, 'index.html', {'books': books})

def search(request):
    query = request.GET.get('q')
    books = Book.objects.filter(title__icontains=query) if query else []
    return render(request, 'index.html', {'books': books, 'query': query})

def category_view(request, category_name):
    books = Book.objects.filter(category__iexact=category_name)
    # __iexact ka matlab - capital/small ignore karo
    return render(request, 'category.html', {'books': books, 'category': category_name})
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'book_detail.html', {'book': book})

# Cart functions - (aapke purane)
def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for book_id, qty in cart.items():
        try:
            book = Book.objects.get(id=int(book_id))
            total += book.price * int(qty)
            items.append({'book': book, 'quantity': qty, 'subtotal': book.price * int(qty)})
        except:
            continue
    return render(request, 'cart.html', {'items': items, 'total': total, 'cart_count': len(items)})

def add_to_cart(request, book_id):
    cart = request.session.get('cart', {})
    book_id = str(book_id)
    cart[book_id] = cart.get(book_id, 0) + 1
    request.session['cart'] = cart
    request.session.modified = True  # <-- ye line sabse important hai
    print("CART ADDED:", cart) # terminal me check karne ke liye
    return redirect('cart')

def buy_now(request, book_id):
    cart = {str(book_id): 1}
    request.session['cart'] = cart
    return redirect('cart')

def remove_from_cart(request, book_id):
    cart = request.session.get('cart', {})
    cart.pop(str(book_id), None)
    request.session['cart'] = cart
    return redirect('cart')

def clear_cart(request):
    request.session['cart'] = {}
    return redirect('cart')

# Checkout
@login_required(login_url='/login/')
def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')
    total = 0
    items = []
    for book_id, qty in cart.items():
        book = get_object_or_404(Book, id=book_id)
        total += book.price * qty
        items.append({'book': book, 'quantity': qty, 'price': book.price})
    
    order = Order.objects.create(user=request.user, total_price=total)
    for i in items:
        OrderItem.objects.create(order=order, book=i['book'], quantity=i['quantity'], price=i['price'])
    
    request.session['cart'] = {}
    return render(request, 'order_success.html', {'order': order})

# --- YE 3 FUNCTION MISSING THE, INKO ADD KARNA THA ---

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect('home')
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required(login_url='/login/')
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_orders.html', {'orders': orders})