from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Sum
from .models import Product, Category
import os
from django.conf import settings

def is_admin(user):
    return user.is_staff or user.is_superuser

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    total_products = Product.objects.count()
    total_categories = Category.objects.count()
    total_stock = Product.objects.aggregate(Sum('stock'))['stock__sum'] or 0
    
    context = {
        'total_products': total_products,
        'total_categories': total_categories,
        'total_stock': total_stock,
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
