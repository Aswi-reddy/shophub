# ShopHub E-Commerce Platform

🛍️ A complete, production-ready e-commerce website built with Django 5.2.10

![Django](https://img.shields.io/badge/Django-5.2.10-green)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.0-purple)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightblue)

## Overview

ShopHub is a full-featured e-commerce platform that provides both an admin dashboard for managing products and a user-friendly storefront for shopping. It includes user authentication with email confirmation, shopping cart, wishlist, secure checkout, and order tracking.

## ✨ Features

### 👥 User Features
- ✅ User registration with email confirmation
- ✅ Secure login system
- ✅ Product browsing with search and filters
- ✅ Shopping cart management (add, update, remove)
- ✅ Wishlist functionality
- ✅ Secure checkout process
- ✅ Order tracking and history
- ✅ User profile management
- ✅ Category-based product filtering

### 🛠️ Admin Features
- ✅ Complete admin dashboard
- ✅ Product CRUD operations with photo upload
- ✅ Category management
- ✅ Order and inventory management
- ✅ Dashboard statistics and analytics
- ✅ Discount management
- ✅ Stock tracking

### 🔒 Security & Technical
- ✅ CSRF protection on all forms
- ✅ Password hashing with Django defaults
- ✅ TLS/SSL email encryption
- ✅ Gmail SMTP authentication
- ✅ Session-based cart (no login required to browse)
- ✅ User authentication for checkout
- ✅ Input validation on both client and server

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip or conda
- Git

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/Aswi-reddy/shophub.git
cd shophub
```

2. **Create virtual environment:**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Navigate to project:**
```bash
cd shoping
```

5. **Run migrations:**
```bash
python manage.py migrate
```

6. **Create superuser:**
```bash
python manage.py createsuperuser
```

7. **Run server:**
```bash
python manage.py runserver
```

8. **Access the site:**
- 🏪 Store: http://localhost:8000/
- 📊 Admin Dashboard: http://localhost:8000/admin-dashboard/
- 📝 Register: http://localhost:8000/accounts/register/
- 🔐 User Login: http://localhost:8000/login/
- 🔐 Admin Login: http://localhost:8000/admin/login/

## 📧 Email Configuration

ShopHub uses Gmail SMTP for sending confirmation emails. To set it up:

1. Generate a Gmail App Password:
   - Go to [Google Account Security](https://myaccount.google.com/security)
   - Enable 2-Factor Authentication
   - Generate an App Password
   - Copy the 16-character password

2. Update `shoping/settings.py`:
```python
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-16-char-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

## 📁 Project Structure

```
shophub/
├── shoping/                    # Django project settings
│   ├── settings.py             # Configuration
│   ├── urls.py                 # URL patterns
│   ├── wsgi.py                 # WSGI server config
│   └── asgi.py                 # ASGI server config
│
├── shop_admin/                 # Admin app
│   ├── models.py               # Product, Category, Order models
│   ├── views.py                # Admin views and logic
│   ├── migrations/             # Database migrations
│   └── templates/              # Admin templates
│
├── users/                      # Users app
│   ├── models.py               # UserProfile, Wishlist
│   ├── views.py                # Shopping and auth views
│   ├── migrations/             # Database migrations
│   └── templates/              # User templates
│
├── templates/                  # Shared templates
│   ├── base.html               # Base template
│   ├── login.html              # Login page
│   ├── shop_admin/             # Admin templates
│   └── users/                  # User templates
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css           # Custom styles
│   └── js/
│
├── media/                      # User uploaded files
│   └── products/               # Product images
│
├── manage.py                   # Django management
├── requirements.txt            # Python dependencies
├── db.sqlite3                  # SQLite database
└── README.md                   # This file
```

## 🗄️ Database Schema

### Category
- id, name, description, created_at, updated_at

### Product
- id, name, description, price, discount, stock
- category_id, photo, is_active, created_at, updated_at

### User (Django Auth)
- id, username, email, first_name, last_name
- password, is_staff, is_active, date_joined

### UserProfile
- id, user_id, phone, address, created_at, updated_at

### Order
- id, order_id (unique), customer_name, customer_email
- customer_phone, shipping_address, total_amount
- status, created_at, updated_at

### OrderItem
- id, order_id, product_id, quantity, price

### Wishlist
- id, user_session, product_id, created_at

## 🔄 User Registration Flow

```
1. User visits /accounts/register/
   ↓
2. Fills in: First Name, Last Name, Email, Username, Password
   ↓
3. Form validates (unique email, matching passwords)
   ↓
4. Account created in database
   ↓
5. Confirmation email sent to registered email ✉️
   ↓
6. User automatically logged in
   ↓
7. Redirected to home page
   ↓
8. Ready to shop!
```

## 🛒 Shopping Flow

```
1. Browse products (no login needed)
   ↓
2. Click "Add to Cart"
   ↓
3. View cart → View Cart page
   ↓
4. Update quantities or remove items
   ↓
5. Click "Checkout"
   ↓
6. Enter shipping details
   ↓
7. Order confirmation
   ↓
8. Track order in profile
```

## 📊 Admin Dashboard

Login with superuser credentials to access:
- **Dashboard**: View statistics and quick links
- **Manage Products**: Add, edit, delete products with discounts
- **Manage Categories**: Create and organize product categories
- **View Orders**: Track all customer orders
- **Inventory**: Monitor product stock levels

## 🎯 API Endpoints

### Authentication
- `POST /accounts/register/` - User registration
- `POST /accounts/login/` - User login
- `GET /accounts/logout/` - User logout
- `GET /accounts/profile/` - View user profile

### Shopping
- `GET /` - Home/Store
- `GET /product/<id>/` - Product details
- `GET /category/<id>/` - Category products
- `GET /cart/` - View cart
- `POST /cart/add/<id>/` - Add to cart
- `POST /checkout/` - Checkout

### Wishlist
- `GET /wishlist/` - View wishlist
- `GET /wishlist/add/<id>/` - Add to wishlist
- `GET /wishlist/remove/<id>/` - Remove from wishlist

## 🔧 Customization

### Change Website Name
Update in `templates/base.html`:
```html
<a class="navbar-brand" href="/">YourSite</a>
```

### Customize Colors
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #0d6efd;
    --success-color: #198754;
    /* ... */
}
```

### Add More Products
Use admin dashboard or Django shell:
```python
python manage.py shell
>>> from shop_admin.models import Category, Product
>>> category = Category.objects.first()
>>> Product.objects.create(
...     name="New Product",
...     description="Description",
...     price=99.99,
...     discount=10,
...     stock=50,
...     category=category
... )
```

## 🧪 Testing

### Manual Testing Checklist
- [ ] User can register with email
- [ ] Confirmation email is received
- [ ] User can login
- [ ] User can browse products
- [ ] Add to cart works
- [ ] Cart calculation is correct
- [ ] Checkout process works
- [ ] Wishlist functionality works
- [ ] Admin can add products
- [ ] Admin can manage categories

## 📋 Requirements

```
Django==5.2.10
Pillow==10.1.0
psycopg2-binary==2.9.9
python-decouple==3.8
```

Install all requirements:
```bash
pip install -r requirements.txt
```

## 🐛 Troubleshooting

### Registration email not sending?
1. Check Gmail app password is correct
2. Verify TLS is enabled in settings
3. Check internet connection
4. Review Django logs

### Static files not loading?
```bash
python manage.py collectstatic
```

### Database errors?
```bash
python manage.py migrate
python manage.py migrate --fake-initial
```

### Create fresh database:
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## 🚀 Deployment

For production, use:
- Gunicorn or uWSGI as WSGI server
- Nginx as reverse proxy
- PostgreSQL as database
- Environment variables for sensitive data
- HTTPS/SSL certificates

Example:
```bash
pip install gunicorn
gunicorn shoping.wsgi
```

## 📝 License

MIT License - feel free to use for personal and commercial projects.

## 👤 Author

**Suman Reddy**
- GitHub: [@Aswi-reddy](https://github.com/Aswi-reddy)

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit with clear messages
5. Push and create a Pull Request

## 📞 Support

For questions or issues:
1. Check the troubleshooting section
2. Create a GitHub issue
3. Include error messages and steps to reproduce

## 🎉 Acknowledgments

Built with:
- Django - Web framework
- Bootstrap - CSS framework
- Pillow - Image processing
- SQLite - Database

---

**Status**: ✅ Production Ready  
**Version**: 1.0.0  
**Last Updated**: February 3, 2026  
**Python**: 3.10+  
**Django**: 5.2.10
├── media/                             # User-uploaded files (products)
│   └── products/
├── static/                            # Static files (CSS, JS)
│   ├── css/
│   │   └── style.css                 # Custom styles
│   └── js/
├── templates/                         # HTML templates
│   ├── base.html                     # Base template
│   ├── admin/                        # Admin templates
│   │   ├── dashboard.html
│   │   ├── product_list.html
│   │   ├── add_product.html
│   │   ├── edit_product.html
│   │   ├── delete_product.html
│   │   ├── category_list.html
│   │   ├── add_category.html
│   │   ├── edit_category.html
│   │   └── delete_category.html
│   └── users/                        # User templates
│       ├── home.html
│       ├── product_detail.html
│       └── category_products.html
├── shoping/                          # Project configuration
│   ├── settings.py                  # Django settings
│   ├── urls.py                      # URL routing
│   ├── wsgi.py
│   └── asgi.py
├── admin/                            # Admin app
│   ├── models.py                    # Product & Category models
│   ├── views.py                     # Admin views (CRUD)
│   ├── admin.py                     # Django admin configuration
│   └── migrations/
└── users/                            # Users app
    ├── models.py
    ├── views.py                     # User views (display)
    └── migrations/
```

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8+
- PostgreSQL or SQLite
- pip (Python package manager)

### Step 1: Clone the Project
```bash
cd c:\Users\suman\Downloads\pro2\shoping
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

### Step 3: Install Dependencies
```bash
pip install django==5.2.10
pip install psycopg2-binary  # For PostgreSQL
pip install pillow  # For image handling
```

### Step 4: Database Configuration
Edit `shoping/settings.py` and configure your database:

**For SQLite (Development):**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

**For PostgreSQL (Production):**
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'shoping',
        'USER': 'root',
        'PASSWORD': 'Reddy@1234',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin)
```bash
python manage.py createsuperuser
# Enter username, email, and password when prompted
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

---

## 📋 URLs & Navigation

### Public Routes (User Interface)
- **Home Page**: `http://localhost:8000/`
- **Product Details**: `http://localhost:8000/product/<id>/`
- **Category Products**: `http://localhost:8000/category/<category_id>/`

### Admin Routes (Staff Only)
- **Admin Dashboard**: `http://localhost:8000/admin-dashboard/`
- **Products List**: `http://localhost:8000/admin/products/`
- **Add Product**: `http://localhost:8000/admin/product/add/`
- **Edit Product**: `http://localhost:8000/admin/product/<id>/edit/`
- **Delete Product**: `http://localhost:8000/admin/product/<id>/delete/`
- **Categories List**: `http://localhost:8000/admin/categories/`
- **Add Category**: `http://localhost:8000/admin/category/add/`
- **Edit Category**: `http://localhost:8000/admin/category/<id>/edit/`
- **Delete Category**: `http://localhost:8000/admin/category/<id>/delete/`
- **Django Admin**: `http://localhost:8000/admin-panel/`

---

## 💾 Database Models

### Category Model
```python
- id (Primary Key)
- name (CharField, max_length=255, unique)
- description (TextField, optional)
- created_at (DateTimeField, auto-generated)
```

### Product Model
```python
- id (Primary Key)
- name (CharField, max_length=255)
- description (TextField)
- price (DecimalField)
- category (ForeignKey → Category)
- discount (IntegerField, 0-100%)
- photo (ImageField)
- stock (IntegerField)
- is_active (BooleanField, default=True)
- created_at (DateTimeField, auto-generated)
- updated_at (DateTimeField, auto-updated)
```

---

## 🎯 Admin Panel Features

### Dashboard
- Total Products Count
- Total Categories Count
- Total Stock Quantity
- Quick Links to Product & Category Management

### Product Management
1. **View Products**
   - Table view with filters
   - Search by name
   - Filter by category
   - Display photo, name, category, price, discount, stock

2. **Add Product**
   - Fill all required fields
   - Upload product photo (JPG, PNG, GIF)
   - Set category, price, discount, stock

3. **Edit Product**
   - Modify any product details
   - Update or change photo
   - Toggle active status

4. **Delete Product**
   - Remove products with confirmation
   - Automatically deletes associated files

### Category Management
1. **View Categories**
   - Card view of all categories
   - Shows product count per category
   - Quick edit/delete buttons

2. **Add Category**
   - Create new product categories
   - Add category name and description

3. **Edit Category**
   - Update category details

4. **Delete Category**
   - Remove categories (only if no products assigned)

---

## 🛒 User Interface Features

### Homepage
- Browse all active products
- Search by product name/description
- Filter by category
- Sort options (Newest, Price Low-High, Price High-Low, Name)
- Pagination (12 products per page)
- Product cards showing:
  - Product image
  - Product name
  - Description preview
  - Price & discounted price
  - Discount badge
  - Stock status
  - "View Details" button

### Product Detail Page
- Full product information
- Large product image
- Original & discounted prices with strikethrough
- Detailed description
- Stock status with quantity
- "Add to Cart" button (UI ready)
- Related products (from same category)
- Breadcrumb navigation

### Category Page
- Products filtered by category
- Search within category
- Sort and filter options
- Pagination
- Back to home link

---

## 🔐 Access Control

- **Public**: Homepage, Product Details, Category Products
- **Admin Only**: All admin routes (enforced with `@user_passes_test(is_admin)`)
  - Redirect to login if not authenticated
  - Redirect to home if not staff member

---

## 🎨 Styling

The application uses:
- **Bootstrap 5.3** for responsive layout
- **Custom CSS** (`static/css/style.css`) for additional styling
- **Responsive design** for mobile, tablet, and desktop

### Color Scheme
- Primary: Blue (#0d6efd)
- Success: Green (#198754)
- Danger: Red (#dc3545)
- Warning: Yellow (#ffc107)
- Info: Cyan (#0dcaf0)

---

## 📝 Sample Data Creation

### Add Sample Category
1. Go to: `http://localhost:8000/admin-dashboard/`
2. Click "Add New Category"
3. Enter category details and save

### Add Sample Products
1. Go to: `http://localhost:8000/admin/product/add/`
2. Fill in:
   - Product Name
   - Description
   - Price (e.g., 99.99)
   - Discount (e.g., 10)
   - Stock (e.g., 50)
   - Category (select from dropdown)
   - Upload product photo
3. Click "Add Product"

### View on Homepage
Products automatically appear on the homepage once added!

---

## 🔧 Future Enhancements

- ✅ Shopping Cart Functionality
- ✅ Order Management
- ✅ User Accounts & Profiles
- ✅ Payment Gateway Integration
- ✅ Product Ratings & Reviews
- ✅ Wishlist Feature
- ✅ Order History
- ✅ Email Notifications
- ✅ Admin Reports & Analytics
- ✅ Inventory Alerts

---

## 📞 Support & Troubleshooting

### Common Issues

**1. Image not uploading?**
- Ensure `media/` directory exists
- Check file permissions
- Verify MEDIA_ROOT and MEDIA_URL in settings.py

**2. Database connection error?**
- Verify PostgreSQL is running (if using PostgreSQL)
- Check database credentials in settings.py
- Run migrations: `python manage.py migrate`

**3. Static files not loading?**
- Run: `python manage.py collectstatic`
- Check STATIC_URL and STATIC_ROOT in settings.py
- Ensure files exist in `static/` directory

**4. Admin panel access denied?**
- Ensure you're logged in with a superuser account
- Create superuser: `python manage.py createsuperuser`
- Verify user has `is_staff=True`

---

## 📄 License

This project is open-source and available for educational purposes.

---

## 🎉 Enjoy Your E-Commerce Platform!

Built with ❤️ using Django
