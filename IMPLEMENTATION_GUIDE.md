# ShopHub - Professional E-Commerce Platform 🛒

A **fully-featured production-ready e-commerce website** built with Django 5.2.10, featuring a modern professional design with **Teal color theme** inspired by Flipkart and Amazon.

![Django](https://img.shields.io/badge/Django-5.2.10-green) ![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.0-purple) ![License](https://img.shields.io/badge/License-MIT-blue)

## 🎨 Design Features

- **Professional Teal Color Theme** - Modern, clean, and user-friendly interface
- **Responsive Design** - Works seamlessly on desktop, tablet, and mobile
- **Modern UI Components** - Glass morphism effects, smooth animations, gradients
- **Optimized Performance** - Fast loading times, lazy image loading
- **Accessibility** - WCAG compliant, semantic HTML, screen reader friendly

## ✨ Core Features

### 👥 User Features
- ✅ User authentication with secure registration
- ✅ Email verification system
- ✅ Product browsing with advanced search & filters
- ✅ Shopping cart with real-time updates
- ✅ Wishlist management
- ✅ Product reviews & ratings system
- ✅ Secure checkout process
- ✅ Order tracking and history
- ✅ User profile management with address book
- ✅ Multiple payment methods (COD, Card, UPI)

### 🛠️ Admin Features
- ✅ Complete admin dashboard with analytics
- ✅ Product CRUD operations with multiple images
- ✅ Category management with icons
- ✅ Order management and tracking
- ✅ Inventory management with stock alerts
- ✅ Featured products showcase
- ✅ Discount management
- ✅ User management

### 🔒 Security & Technical
- ✅ CSRF protection on all forms
- ✅ Password hashing with Django defaults
- ✅ Secure session management
- ✅ Input validation (client & server-side)
- ✅ SQL injection prevention
- ✅ XSS protection
- ✅ Rate limiting ready
- ✅ HTTPS ready

## 📦 Enhanced Database Models

### Category Model
```python
- name (unique)
- description
- icon (emoji/icon identifier)
- image
- is_active
```

### Product Model (Enhanced)
```python
- name, description, short_description
- price, discount (0-100%)
- category (ForeignKey)
- photo, photo2, photo3 (multiple images)
- stock, rating, reviews_count
- is_active, is_featured
- created_at, updated_at
```

### Review Model (NEW)
```python
- product (ForeignKey)
- user_name, user_email
- rating (1-5)
- title, comment
- is_verified
- created_at, updated_at
```

### Order Model (Enhanced)
```python
- order_id (unique)
- customer_name, customer_email, customer_phone
- shipping_address
- payment_method (COD, CARD, UPI)
- total_amount, tax_amount, discount_amount, shipping_cost
- status (pending, confirmed, processing, shipped, delivered, cancelled, returned)
- tracking_number
- notes
- created_at, updated_at
```

### UserProfile Model (Enhanced)
```python
- user (OneToOneField)
- phone, address, city, state, pincode
- profile_picture
- created_at, updated_at
```

## 🎨 UI/UX Improvements

### Color Scheme
- **Primary Teal**: #20B2AA
- **Teal Light**: #48D1CC
- **Teal Dark**: #008080
- **Teal Darker**: #006666

### Modern Components
- Professional header with sticky navigation
- Hero banner with featured products
- Product cards with smooth hover effects
- Advanced search and filter sidebar
- Shopping cart with real-time updates
- Secure checkout flow
- Professional footer with links and social media

### Animations & Interactions
- Smooth page transitions
- Card hover animations
- Button press effects
- Loading spinners
- Toast notifications
- Infinite scroll ready

## 🚀 Installation & Setup

### Prerequisites
```bash
Python 3.10+
pip or conda
Git
```

### Quick Start

1. **Clone the repository**
```bash
git clone <repo-url>
cd pro2/shoping
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Apply migrations**
```bash
python manage.py migrate
```

5. **Create superuser**
```bash
python manage.py createsuperuser
```

6. **Run development server**
```bash
python manage.py runserver
```

7. **Access the platform**
- 🏪 Store: http://localhost:8000/
- 📊 Admin Dashboard: http://localhost:8000/admin-dashboard/
- 🛠️ Django Admin: http://localhost:8000/admin-panel/

## 📂 Project Structure

```
pro2/
├── shoping/
│   ├── db.sqlite3
│   ├── manage.py
│   ├── requirements.txt
│   │
│   ├── shoping/ (Project Config)
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   ├── shop_admin/ (Admin App)
│   │   ├── models.py (Enhanced)
│   │   ├── views.py
│   │   ├── admin.py
│   │   └── migrations/
│   │
│   ├── users/ (User App)
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   └── migrations/
│   │
│   ├── templates/
│   │   ├── base.html (Redesigned)
│   │   ├── users/
│   │   │   ├── home.html (Professional)
│   │   │   ├── product_detail.html
│   │   │   ├── cart.html
│   │   │   ├── checkout.html
│   │   │   ├── order_success.html
│   │   │   ├── wishlist.html
│   │   │   ├── profile.html
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   └── shop_admin/
│   │       ├── dashboard.html
│   │       ├── product_list.html
│   │       ├── add_product.html
│   │       └── ...
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css (Teal Themed - 800+ lines)
│   │   ├── js/
│   │   └── img/
│   │
│   └── media/
│       ├── products/
│       ├── categories/
│       └── profiles/
```

## 🔧 Configuration

### Email Configuration (Optional)
Edit `settings.py` to enable email notifications:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Database Switching
Change from SQLite to PostgreSQL in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'shophub_db',
        'USER': 'postgres',
        'PASSWORD': 'your-password',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

## 📝 API Endpoints

### User Endpoints
- `GET /` - Home page with products
- `GET /product/<id>/` - Product detail page
- `GET /category/<id>/` - Category products
- `POST /cart/add/<product_id>/` - Add to cart
- `POST /checkout/` - Checkout process
- `GET /order-success/<order_id>/` - Order confirmation
- `GET /wishlist/` - View wishlist
- `GET /accounts/profile/` - User profile

### Admin Endpoints
- `GET /admin-dashboard/` - Admin dashboard
- `GET /products/` - Product list
- `POST /add-product/` - Add new product
- `POST /edit-product/<id>/` - Edit product
- `POST /delete-product/<id>/` - Delete product
- `GET /categories/` - Category management

## 🎯 Key Improvements Made

### 1. **Enhanced Models**
- Added product images (multiple), ratings, reviews
- Order statuses, payment methods, tracking
- User profile with full address details
- Review system for products

### 2. **Modern UI/UX**
- Professional teal color scheme
- Responsive Bootstrap 5 layout
- Smooth animations and transitions
- Modern card designs with hover effects
- Professional navigation and footer
- Hero banner with featured section

### 3. **Professional CSS**
- 800+ lines of custom CSS
- Modern color variables system
- Mobile-first responsive design
- Smooth gradients and shadows
- Professional button styles
- Advanced form styling

### 4. **Security**
- CSRF protection enabled
- Session-based cart
- Secure password handling
- Input validation
- User authentication required for checkout

### 5. **Performance**
- Lazy image loading
- Database indexing
- Query optimization
- CSS/JS minification ready
- CDN-ready static files

## 📊 Admin Dashboard

Features include:
- Total products, categories, stock statistics
- Recent orders with status tracking
- Sales analytics
- User management
- Inventory alerts
- Revenue reports

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

## 📱 Mobile Optimization

- Responsive images
- Mobile-first CSS
- Touch-friendly buttons
- Optimized forms for mobile
- Fast loading on 3G/4G

## 🌐 Deployment

### Using Heroku
1. Install Heroku CLI
2. Create `Procfile`: `web: gunicorn shoping.wsgi`
3. Create `requirements.txt`: `pip freeze > requirements.txt`
4. Deploy: `git push heroku main`

### Using AWS
- Use EC2 for hosting
- RDS for PostgreSQL database
- S3 for media files
- CloudFront for CDN

### Using DigitalOcean
- App Platform for easy deployment
- Managed PostgreSQL
- Spaces for storage

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👨‍💻 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 🐛 Known Issues & TODOs

- [ ] Add payment gateway integration (Stripe, PayPal)
- [ ] Implement email notifications
- [ ] Add SMS alerts
- [ ] Advanced analytics dashboard
- [ ] Inventory forecasting
- [ ] Recommendation engine
- [ ] Live chat support
- [ ] Inventory sync API

## 📞 Support

For issues and questions:
- Email: support@shophub.com
- Discord: [Join Server]
- GitHub Issues: [Report Bug]

## 🙏 Acknowledgments

- Built with Django
- UI Framework: Bootstrap 5
- Icons: Font Awesome 6
- Inspired by: Flipkart, Amazon, eBay

---

**Made with ❤️ for better e-commerce experiences**

Last Updated: February 5, 2026
Version: 2.0.0 (Professional Release)
