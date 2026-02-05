from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.db.models import Sum, Count, Q
from django.core.paginator import Paginator
from django.utils import timezone
from .models import Product, Category, Order, OrderItem, UserProfile
import os
from django.conf import settings

def is_admin(user):
    return user.is_staff or user.is_superuser

def admin_login(request):
    if request.user.is_authenticated:
        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin-dashboard')
        else:
            return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None and (user.is_staff or user.is_superuser):
            login(request, user)
            messages.success(request, f'Welcome back, Admin {user.first_name or user.username}!')
            return redirect('admin-dashboard')
        else:
            messages.error(request, 'Invalid admin credentials.')
    
    return render(request, 'shop_admin/login.html')

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    try:
        # Product Statistics
        total_products = Product.objects.count()
        active_products = Product.objects.filter(is_active=True).count()
        featured_products = Product.objects.filter(is_featured=True).count()
        out_of_stock = Product.objects.filter(stock=0).count()
        
        # Category Statistics
        total_categories = Category.objects.count()
        active_categories = Category.objects.filter(is_active=True).count()
        
        # Stock Statistics
        total_stock = Product.objects.aggregate(Sum('stock'))['stock__sum'] or 0
        low_stock = Product.objects.filter(stock__gt=0, stock__lte=5).count()
        
        # Order Statistics
        total_orders = Order.objects.count()
        pending_orders = Order.objects.filter(status='pending').count()
        processing_orders = Order.objects.filter(status='processing').count()
        shipped_orders = Order.objects.filter(status='shipped').count()
        delivered_orders = Order.objects.filter(status='delivered').count()
        cancelled_orders = Order.objects.filter(status='cancelled').count()
        
        # Revenue Statistics
        total_revenue = Order.objects.filter(status='delivered').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        monthly_revenue = Order.objects.filter(
            status='delivered',
            created_at__month=timezone.now().month,
            created_at__year=timezone.now().year
        ).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        
        # User Statistics
        total_users = UserProfile.objects.count()
        
        # Recent Orders
        recent_orders = Order.objects.order_by('-created_at')[:5]
        
        # Low Stock Products
        low_stock_products = Product.objects.filter(stock__gt=0, stock__lte=5).order_by('stock')[:5]
        
        context = {
            'total_products': total_products,
            'active_products': active_products,
            'featured_products': featured_products,
            'out_of_stock': out_of_stock,
            'total_categories': total_categories,
            'active_categories': active_categories,
            'total_stock': total_stock,
            'low_stock': low_stock,
            'total_orders': total_orders,
            'pending_orders': pending_orders,
            'processing_orders': processing_orders,
            'shipped_orders': shipped_orders,
            'delivered_orders': delivered_orders,
            'cancelled_orders': cancelled_orders,
            'total_revenue': total_revenue,
            'monthly_revenue': monthly_revenue,
            'total_users': total_users,
            'recent_orders': recent_orders,
            'low_stock_products': low_stock_products,
        }
        return render(request, 'shop_admin/dashboard.html', context)
    except Exception as e:
        # If there's an error, show a simple dashboard
        messages.error(request, f'Error loading dashboard: {str(e)}')
        context = {
            'total_products': 0,
            'active_products': 0,
            'featured_products': 0,
            'out_of_stock': 0,
            'total_categories': 0,
            'active_categories': 0,
            'total_stock': 0,
            'low_stock': 0,
            'total_orders': 0,
            'pending_orders': 0,
            'processing_orders': 0,
            'shipped_orders': 0,
            'delivered_orders': 0,
            'cancelled_orders': 0,
            'total_revenue': 0,
            'monthly_revenue': 0,
            'total_users': 0,
            'recent_orders': [],
            'low_stock_products': [],
        }
        return render(request, 'shop_admin/dashboard.html', context)

@login_required
@user_passes_test(is_admin)
def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    
    if request.method == 'GET':
        category_id = request.GET.get('category')
        search = request.GET.get('search', '')
        
        if category_id:
            products = products.filter(category_id=category_id)
        if search:
            products = products.filter(name__icontains=search)
    
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'shop_admin/product_list.html', context)

@login_required
@user_passes_test(is_admin)
def add_product(request):
    categories = Category.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        price_str = request.POST.get('price', '0')
        category_id = request.POST.get('category')
        discount_str = request.POST.get('discount', '0')
        stock_str = request.POST.get('stock', '0')
        photo = request.FILES.get('photo')
        
        # INPUT VALIDATION
        errors = []
        
        if not name:
            errors.append('Product name is required')
        
        if not description:
            errors.append('Product description is required')
        
        try:
            price = float(price_str)
            if price < 0:
                errors.append('Price cannot be negative')
        except ValueError:
            errors.append('Price must be a valid number')
            price = 0
        
        try:
            discount = int(discount_str)
            if discount < 0 or discount > 100:
                errors.append('Discount must be between 0-100%')
            discount = max(0, min(100, discount))
        except ValueError:
            errors.append('Discount must be a valid number')
            discount = 0
        
        try:
            stock = int(stock_str)
            if stock < 0:
                errors.append('Stock cannot be negative')
            stock = max(0, stock)
        except ValueError:
            errors.append('Stock must be a valid number')
            stock = 0
        
        if not category_id:
            errors.append('Please select a category')
        
        if not photo:
            errors.append('Product photo is required')
        
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'shop_admin/add_product.html', {
                'categories': categories,
                'form_data': request.POST
            })
        
        try:
            category = Category.objects.get(id=category_id)
            product = Product(
                name=name,
                description=description,
                price=price,
                category=category,
                discount=discount,
                stock=stock,
                photo=photo
            )
            product.save()
            messages.success(request, f'Product "{name}" added successfully!')
            return redirect('product-list')
        except Exception as e:
            messages.error(request, f'Error saving product: {str(e)}')
    
    return render(request, 'shop_admin/add_product.html', {'categories': categories})

@login_required
@user_passes_test(is_admin)
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        price_str = request.POST.get('price', str(product.price))
        category_id = request.POST.get('category')
        discount_str = request.POST.get('discount', str(product.discount))
        stock_str = request.POST.get('stock', str(product.stock))
        is_active = request.POST.get('is_active') == 'on'
        photo = request.FILES.get('photo')
        
        # INPUT VALIDATION
        errors = []
        
        if not name:
            errors.append('Product name is required')
        
        if not description:
            errors.append('Product description is required')
        
        try:
            price = float(price_str)
            if price < 0:
                errors.append('Price cannot be negative')
        except ValueError:
            errors.append('Invalid price format')
            price = product.price
        
        try:
            discount = int(discount_str)
            if discount < 0 or discount > 100:
                errors.append('Discount must be 0-100%')
            discount = max(0, min(100, discount))
        except ValueError:
            errors.append('Invalid discount format')
            discount = product.discount
        
        try:
            stock = int(stock_str)
            if stock < 0:
                errors.append('Stock cannot be negative')
            stock = max(0, stock)
        except ValueError:
            errors.append('Invalid stock format')
            stock = product.stock
        
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'shop_admin/edit_product.html', {
                'product': product,
                'categories': categories,
                'form_data': request.POST
            })
        
        # Update product fields
        product.name = name
        product.description = description
        product.price = price
        product.category_id = category_id
        product.discount = discount
        product.stock = stock
        product.is_active = is_active
        
        # SAFE IMAGE HANDLING
        if photo:
            try:
                if product.photo:
                    old_photo_path = os.path.join(settings.MEDIA_ROOT, str(product.photo))
                    try:
                        if os.path.exists(old_photo_path):
                            os.remove(old_photo_path)
                    except Exception as file_error:
                        print(f"Warning: Could not delete old image: {file_error}")
                product.photo = photo
            except Exception as e:
                messages.error(request, f'Error uploading image: {str(e)}')
        
        try:
            product.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('product-list')
        except Exception as e:
            messages.error(request, f'Error saving product: {str(e)}')
    
    return render(request, 'shop_admin/edit_product.html', {'product': product, 'categories': categories})

@login_required
@user_passes_test(is_admin)
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        if product.photo:
            photo_path = os.path.join(settings.MEDIA_ROOT, str(product.photo))
            if os.path.exists(photo_path):
                os.remove(photo_path)
        
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product-list')
    
    return render(request, 'shop_admin/delete_product.html', {'product': product})

@login_required
@user_passes_test(is_admin)
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'shop_admin/category_list.html', {'categories': categories})

@login_required
@user_passes_test(is_admin)
def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        if Category.objects.filter(name=name).exists():
            messages.error(request, 'Category already exists!')
        else:
            Category.objects.create(name=name, description=description)
            messages.success(request, 'Category added successfully!')
            return redirect('category-list')
    
    return render(request, 'shop_admin/add_category.html')

@login_required
@user_passes_test(is_admin)
def edit_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    
    if request.method == 'POST':
        category.name = request.POST.get('name')
        category.description = request.POST.get('description')
        category.save()
        messages.success(request, 'Category updated successfully!')
        return redirect('category-list')
    
    return render(request, 'shop_admin/edit_category.html', {'category': category})

@login_required
@user_passes_test(is_admin)
def delete_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    
    if category.products.exists():
        messages.error(request, 'Cannot delete category with products!')
        return redirect('category-list')
    
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully!')
        return redirect('category-list')
    
    return render(request, 'shop_admin/delete_category.html', {'category': category})

# Order Management Views
@login_required
@user_passes_test(is_admin)
def order_list(request):
    orders = Order.objects.select_related().order_by('-created_at')
    
    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    # Search by order ID or customer name
    search = request.GET.get('search', '')
    if search:
        orders = orders.filter(
            Q(order_id__icontains=search) |
            Q(customer_name__icontains=search) |
            Q(customer_email__icontains=search)
        )
    
    paginator = Paginator(orders, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'status_choices': Order.STATUS_CHOICES,
        'current_status': status_filter,
        'search': search,
    }
    return render(request, 'shop_admin/order_list.html', context)

@login_required
@user_passes_test(is_admin)
def order_detail(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    order_items = order.items.select_related('product').all()
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        tracking_number = request.POST.get('tracking_number', '')
        notes = request.POST.get('notes', '')
        
        if new_status and new_status != order.status:
            order.status = new_status
            if tracking_number:
                order.tracking_number = tracking_number
            if notes:
                order.notes = notes
            order.save()
            messages.success(request, f'Order status updated to {order.get_status_display()}')
            return redirect('order-detail', order_id=order.order_id)
    
    context = {
        'order': order,
        'order_items': order_items,
    }
    return render(request, 'shop_admin/order_detail.html', context)

@login_required
@user_passes_test(is_admin)
def update_order_status(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            messages.success(request, f'Order {order.order_id} status updated to {order.get_status_display()}')
        else:
            messages.error(request, 'Invalid status')
    
    return redirect('order-list')
