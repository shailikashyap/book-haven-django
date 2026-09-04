from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('fiction/', views.search, name='fiction'),
    path('search/', views.search, name='search'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    path('register/', views.register_view, name='register'),