from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('fiction/', views.fiction, name='fiction'),
    path('search/', views.search, name='search'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('buy-now/<int:book_id>/', views.buy_now, name='buy_now'),
    path('cart/', views.cart_view, name='cart'),
    path('remove/<int:book_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('clear-cart/', views.clear_cart, name='clear_cart'),
]