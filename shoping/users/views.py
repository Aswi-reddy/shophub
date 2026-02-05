from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib import messages
from django import forms
from shop_admin.models import Product, Category, Order, OrderItem, Wishlist, UserProfile
from decimal import Decimal


# Custom Registration Form with Email Field
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Enter your email address')
    first_name = forms.CharField(max_length=30, required=True, help_text='Enter your first name')
    last_name = forms.CharField(max_length=150, required=False, help_text='Enter your last name (optional)')
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username', 'password1', 'password2')
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered. Please use a different email.')
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user

def get_session_id(request):
    """Get or create session ID for anonymous users"""
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key

def home(request):
    products = Product.objects.filter(is_active=True).select_related('category')
    categories = Category.objects.all()
    
    if request.method == 'GET':
        category_id = request.GET.get('category')
        search = request.GET.get('search', '')
        sort = request.GET.get('sort', '-created_at')
        
        if category_id:
            products = products.filter(category_id=category_id)
        if search:
            products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
        
        if sort == 'price_low':
            products = products.order_by('price')
        elif sort == 'price_high':
            products = products.order_by('-price')
        elif sort == 'name':
            products = products.order_by('name')
        else:
            products = products.order_by(sort)
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get cart count
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'total_products': products.count(),
        'cart_count': cart_count,
    }
    return render(request, 'users/home.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product.objects.select_related('category'), id=product_id, is_active=True)
    related_products = Product.objects.filter(
        category=product.category, 
        is_active=True
    ).exclude(id=product_id).select_related('category')[:4]
    
    # Get cart count
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    
    # Check if product is in wishlist
    session_id = get_session_id(request)
    in_wishlist = Wishlist.objects.filter(user_session=session_id, product=product).exists()
    
    context = {
        'product': product,
        'related_products': related_products,
        'discounted_price': product.get_discounted_price(),
        'cart_count': cart_count,
        'in_wishlist': in_wishlist,
    }
    return render(request, 'users/product_detail.html', context)

def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category, is_active=True).select_related('category')
    categories = Category.objects.all()
    
    if request.method == 'GET':
        search = request.GET.get('search', '')
        sort = request.GET.get('sort', '-created_at')
        
        if search:
            products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
        
        if sort == 'price_low':
            products = products.order_by('price')
        elif sort == 'price_high':
            products = products.order_by('-price')
        elif sort == 'name':
            products = products.order_by('name')
        else:
            products = products.order_by(sort)
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get cart count
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    
    context = {
        'category': category,
        'page_obj': page_obj,
        'categories': categories,
        'cart_count': cart_count,
    }
    return render(request, 'users/category_products.html', context)


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': float(product.get_discounted_price()),
            'quantity': 1,
            'photo': product.photo.url if product.photo else '',
        }
    
    request.session['cart'] = cart
    messages.success(request, f'{product.name} added to cart!')
    return redirect('view-cart')


def view_cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = 0
    
    for product_id, item in cart.items():
        item_total = Decimal(str(item['price'])) * item['quantity']
        cart_items.append({
            'product_id': product_id,
            'name': item['name'],
            'price': item['price'],
            'quantity': item['quantity'],
            'photo': item['photo'],
            'total': item_total,
        })
        total += item_total
    
    cart_count = sum(item['quantity'] for item in cart.values())
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'cart_count': cart_count,
    }
    return render(request, 'users/cart.html', context)


def update_cart(request, product_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})
        
        if str(product_id) in cart:
            if quantity > 0:
                cart[str(product_id)]['quantity'] = quantity
            else:
                del cart[str(product_id)]
            
            request.session['cart'] = cart
            messages.success(request, 'Cart updated!')
    
    return redirect('view-cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
        messages.success(request, 'Item removed from cart!')
    
    return redirect('view-cart')


def checkout(request):
    cart = request.session.get('cart', {})
    
    if not cart:
        messages.error(request, 'Your cart is empty!')
        return redirect('home')
    
    if request.method == 'POST':
        # Get customer details
        customer_name = request.POST.get('customer_name')
        customer_email = request.POST.get('customer_email')
        customer_phone = request.POST.get('customer_phone')
        shipping_address = request.POST.get('shipping_address')
        
        # Calculate total
        total = sum(Decimal(str(item['price'])) * item['quantity'] for item in cart.values())
        
        # Create order
        order = Order.objects.create(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            shipping_address=shipping_address,
            total_amount=total,
        )
        
        # Create order items
        for product_id, item in cart.items():
            product = Product.objects.get(id=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item['quantity'],
                price=Decimal(str(item['price'])),
            )
            
            # Reduce stock
            product.stock -= item['quantity']
            product.save()
        
        # Clear cart
        request.session['cart'] = {}
        
        messages.success(request, f'Order placed successfully! Your Order ID: {order.order_id}')
        return redirect('order-success', order_id=order.order_id)
    
    # Calculate total for display
    cart_items = []
    total = 0
    
    for product_id, item in cart.items():
        item_total = Decimal(str(item['price'])) * item['quantity']
        cart_items.append({
            'name': item['name'],
            'price': item['price'],
            'quantity': item['quantity'],
            'total': item_total,
        })
        total += item_total
    
    cart_count = sum(item['quantity'] for item in cart.values())
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'cart_count': cart_count,
    }
    return render(request, 'users/checkout.html', context)


def order_success(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    
    context = {
        'order': order,
    }
    return render(request, 'users/order_success.html', context)


def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    session_id = get_session_id(request)
    
    wishlist_item, created = Wishlist.objects.get_or_create(
        user_session=session_id,
        product=product
    )
    
    if created:
        messages.success(request, f'{product.name} added to wishlist!')
    else:
        messages.info(request, f'{product.name} is already in your wishlist!')
    
    return redirect(request.META.get('HTTP_REFERER', 'home'))


def remove_from_wishlist(request, product_id):
    session_id = get_session_id(request)
    
    try:
        wishlist_item = Wishlist.objects.get(
            user_session=session_id,
            product_id=product_id
        )
        product_name = wishlist_item.product.name
        wishlist_item.delete()
        messages.success(request, f'{product_name} removed from wishlist!')
    except Wishlist.DoesNotExist:
        messages.error(request, 'Item not found in wishlist!')
    
    return redirect('view-wishlist')


def view_wishlist(request):
    session_id = get_session_id(request)
    wishlist_items = Wishlist.objects.filter(user_session=session_id).select_related('product')
    
    # Get cart count
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    
    context = {
        'wishlist_items': wishlist_items,
        'cart_count': cart_count,
    }
    return render(request, 'users/wishlist.html', context)


def user_login(request):
    if request.user.is_authenticated:
        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin-dashboard')
        else:
            return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.is_staff or user.is_superuser:
                messages.success(request, f'Welcome back, Admin {user.first_name or user.username}!')
                return redirect('admin-dashboard')
            else:
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                next_url = request.POST.get('next') or 'home'
                return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    
    next_url = request.GET.get('next', '')
    context = {'next': next_url}
    return render(request, 'users/login.html', context)


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Send welcome email to registered email
            try:
                subject = '✅ Welcome to ShopHub! Registration Confirmed'
                message = f'''Hello {user.first_name or user.username},

🎉 Welcome to ShopHub!

Your account has been successfully registered with the following details:

📧 Email: {user.email}
👤 Username: {user.username}
👨 Name: {user.first_name} {user.last_name}

We're excited to have you on board! You can now:
✅ Browse our amazing collection of products
✅ Add items to your shopping cart
✅ Create a wishlist of your favorite items
✅ Checkout securely and place orders
✅ Track your orders in real-time

🛍️ Start Shopping Now!
Visit: http://127.0.0.1:8000/

If you have any questions or need assistance, please don't hesitate to reach out.

Happy Shopping!

Best regards,
ShopHub Team
🛒 Your Online Shopping Destination

---
This is an automated email. Please do not reply to this message.
If you did not register for this account, please ignore this email.'''
                
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [user.email],
                    fail_silently=False,
                )
                messages.success(request, f'✅ Account created successfully! Welcome {user.first_name}! A confirmation email has been sent to {user.email}')
            except Exception as e:
                messages.warning(request, f'✅ Account created for {user.username}! However, confirmation email could not be sent. Error: {str(e)}')
            
            login(request, user)
            return redirect('home')
        else:
            # Show form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'users/register.html', context)


@login_required
def profile(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        user_profile.phone = request.POST.get('phone', '')
        user_profile.address = request.POST.get('address', '')
        user_profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    # Get user's orders
    orders = Order.objects.filter(customer_email=request.user.email).order_by('-created_at')
    
    # Get cart count
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())
    
    context = {
        'user_profile': user_profile,
        'orders': orders,
        'cart_count': cart_count,
    }
    return render(request, 'users/profile.html', context)


def user_logout(request):
    """Custom logout view that shows a message and redirects"""
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('home')

def navigation(request):
    """Navigation helper page to help users find admin and user portals"""
    return render(request, 'navigation.html')
