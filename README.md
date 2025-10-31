# Elite Gamers Shop - E-commerce Website

A Django-based e-commerce platform for gaming accessories, consoles, and games. This project provides a fully functional online store with user accounts, shopping cart, checkout, and order history.

---

## Table of Contents

- [Features](#features)  
- [Technologies Used](#technologies-used)  
- [Installation](#installation)  
- [Usage](#usage)  
- [Screenshots](#screenshots)  
- [Future Features](#future-features)  
- [License](#license)  

---

## Features

### User Accounts
- User registration and login using Django's authentication system.
- Personalized greeting after login.
- Ability to view account details.
- Logout functionality.

### Product & Category Management
- Categorized products (e.g., Consoles, Accessories, Games).
- Product details page with image, description, price, and stock.
- Homepage displays latest products.
- Category pages list products within a category.

### Shopping Cart
- Add products to cart with desired quantity.
- Update product quantity in cart.
- Remove products from cart.
- Cart summary displays all selected products and total price.

### Checkout
- Simple checkout form collecting shipping details (name, address, city, phone).
- Generates an order summary.
- Clears cart after checkout.

### Order History
- Orders linked to user accounts.
- Display past orders with details:
  - Order ID, date, total amount, status.
  - List of products purchased with quantity and price.

### Frontend
- Responsive layout using custom CSS.
- Dark-themed design for gaming aesthetics.
- Interactive elements: hover effects on products and buttons.

---

## Technologies Used
- **Backend:** Django 5.x
- **Frontend:** HTML, CSS
- **Database:** SQLite (default, can switch to PostgreSQL)
- **Python Version:** 3.13

---

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/Collins096/ecommerce_website.git
cd ecommerce_website

Create a virtual environment

python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # macOS/Linux


Install dependencies

pip install -r requirements.txt


Apply migrations

python manage.py migrate


Create a superuser (optional)

python manage.py createsuperuser


Run the development server

python manage.py runserver

Usage

Visit http://127.0.0.1:8000/ to access the homepage.

Browse products by category or search for specific products.

Add items to your cart and proceed to checkout.

Register/login to view past orders and manage your account.

Screenshots

(Add screenshots of your homepage, product page, cart, checkout, and order history here)

Future Features

Payment Integration: M-Pesa or other payment gateways.

Admin Panel Enhancements: Add/edit products and categories.

Search and Filters: Allow users to filter products by price, category, or popularity.

Email Notifications: Send confirmation emails after orders.

License

This project is open-source and free to use under the MIT License.
