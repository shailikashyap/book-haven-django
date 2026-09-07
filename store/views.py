from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Book, Order, OrderItem, Cart

# Home, Search, Category, Book Detail - (aapke purane wale rehne do)
def home(request):
    books = Book.objects.all()[:8]
    return render(request, 'store/index.html', {'books': books})

from django.db.models import Q
from django.db.models import Q

def search(request):
    query = request.GET.get('q', '').strip()
    books = []
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(category__icontains=query) | Q(author__icontains=query)
        )
        print(f"Search '{query}' -> Found {books.count()} books")  # ye terminal me dikhega
    
    return render(request, 'store/search.html', {'books': books, 'query': query})
def category_view(request, category_name):
    books = Book.objects.filter(category__iexact=category_name)
    # __iexact ka matlab - capital/small ignore karo
    return render(request, 'store/category.html', {'books': books, 'category': category_name})
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'store/book_detail.html', {'book': book})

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
    return render(request, 'store/cart.html', {'items': items, 'total': total, 'cart_count': len(items)})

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
def checkout_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')
    
    items = []
    total = 0
    for book_id, qty in cart.items():
        try:
            book = Book.objects.get(id=int(book_id))
            total += book.price * int(qty)
            items.append({'book': book, 'quantity': qty})
        except:
            continue

    if request.method == 'POST':
        # Order banao
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            pincode=request.POST.get('pincode'),
            payment_method=request.POST.get('payment_method'),
            total_price=total
        )
        # Har book ko OrderItem me save karo - YE SABSE JARURI HAI
        for it in items:
            OrderItem.objects.create(
                order=order,
                book=it['book'],
                quantity=it['quantity'],
                price=it['book'].price
            )
        
        # Cart khali karo
        request.session['cart'] = {}
        request.session.modified = True
        return redirect('order_success')

    return render(request, 'store/checkout.html', {'items': items, 'total': total})

# --- YE 3 FUNCTION MISSING THE, INKO ADD KARNA THA ---

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect('home')
    return render(request, 'store/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'store/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required(login_url='/login/')
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/my_orders.html', {'orders': orders})
def my_orders_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    # Har order ke items nikalne ke liye
    all_data = []
    for order in orders:
        items = OrderItem.objects.filter(order=order)
        all_data.append({'order': order, 'items': items})
    
    return render(request, 'store/my_orders.html', {'all_data': all_data})
def order_success(request):
    return render(request, 'store/order_success.html')