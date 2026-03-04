from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from store import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('add/', views.add_item, name='add_item'),
    
    # Auth
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),

    # Items
    path('item/<int:pk>/', views.item_detail, name='item_detail'),
    path('item/<int:pk>/delete/', views.delete_item, name='delete_item'),
    
    # Dashboard & Edit
    path('my-listings/', views.my_listings, name='my_listings'),
    path('item/<int:pk>/edit/', views.edit_item, name='edit_item'),
    
    # NEW: Buy & Rent Logic
    path('item/<int:pk>/buy/', views.buy_item, name='buy_item'),
    path('item/<int:pk>/rent/', views.rent_item, name='rent_item'),
    path('order/<int:order_id>/confirm/', views.confirm_order, name='confirm_order'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)