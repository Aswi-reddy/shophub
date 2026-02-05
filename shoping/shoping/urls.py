"""
URL configuration for shoping project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from users import views as user_views
from shop_admin import views as admin_views

urlpatterns = [
    path('admin-panel/', admin.site.urls),
    
    # Authentication URLs
    path('login/', user_views.user_login, name='user-login'),
    path('admin/login/', admin_views.admin_login, name='admin-login'),
    path('accounts/logout/', user_views.user_logout, name='logout'),
    path('accounts/register/', user_views.register, name='register'),
    path('accounts/profile/', user_views.profile, name='profile'),
    path('navigation/', user_views.navigation, name='navigation'),
    
    # User URLs
    path('', user_views.home, name='home'),
    path('product/<int:product_id>/', user_views.product_detail, name='product-detail'),
    path('category/<int:category_id>/', user_views.category_products, name='category-products'),
    
    # Cart & Checkout URLs
    path('cart/', user_views.view_cart, name='view-cart'),
    path('cart/add/<int:product_id>/', user_views.add_to_cart, name='add-to-cart'),
    path('cart/update/<int:product_id>/', user_views.update_cart, name='update-cart'),
    path('cart/remove/<int:product_id>/', user_views.remove_from_cart, name='remove-from-cart'),
    path('checkout/', user_views.checkout, name='checkout'),
    path('order-success/<str:order_id>/', user_views.order_success, name='order-success'),
    
    # Wishlist URLs
    path('wishlist/', user_views.view_wishlist, name='view-wishlist'),
    path('wishlist/add/<int:product_id>/', user_views.add_to_wishlist, name='add-to-wishlist'),
    path('wishlist/remove/<int:product_id>/', user_views.remove_from_wishlist, name='remove-from-wishlist'),
    
    # Admin URLs
    path('admin-dashboard/', admin_views.admin_dashboard, name='admin-dashboard'),
    path('admin/products/', admin_views.product_list, name='product-list'),
    path('admin/product/add/', admin_views.add_product, name='add-product'),
    path('admin/product/<int:product_id>/edit/', admin_views.edit_product, name='edit-product'),
    path('admin/product/<int:product_id>/delete/', admin_views.delete_product, name='delete-product'),
    path('admin/categories/', admin_views.category_list, name='category-list'),
    path('admin/category/add/', admin_views.add_category, name='add-category'),
    path('admin/category/<int:category_id>/edit/', admin_views.edit_category, name='edit-category'),
    path('admin/category/<int:category_id>/delete/', admin_views.delete_category, name='delete-category'),
    path('admin/orders/', admin_views.order_list, name='order-list'),
    path('admin/order/<str:order_id>/', admin_views.order_detail, name='order-detail'),
    path('admin/order/<str:order_id>/status/', admin_views.update_order_status, name='update-order-status'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
