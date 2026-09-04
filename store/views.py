from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Book
from django.db.models import Q

def home(request):
    books = Book.objects.all().order_by('-id')[:8]
    return render(request, 'index.html', {'books': books})

def search(request):
    q = request.GET.get('q', '').strip()
    if 'fiction' in request.path.lower():
        q = 'fiction'
    if 'science' in request.path.lower():
        q = 'science'
    if q:
        books = Book.objects.filter(Q(title__icontains=q) | Q(category__icontains=q))
    else:
        books = Book.objects.all()
    return render(request, 'search.html', {'books': books, 'query': q})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "invalid username or password!")
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm_password')
        if password != confirm:
            messages.error(request, "Password  do not match!")
            return render(request, 'register.html')
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return render(request, 'register.html')
        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully!")
        return redirect('login')
    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    return redirect('home')