# ================================
#  store/views.py
#  Elite Gamers Shop
# ================================

from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.views.decorators.http import require_POST, require_http_methods
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Product, Category
from .forms import SignUpForm
from .cart import Cart


# ==========================
#  HOME PAGE VIEW
# ==========================
def home(request):
    """
    Displays the homepage with all categories and featured products.
    """
    categories = Category.objects.all()
    products = Product.objects.order_by('-created_at')[:8]  # Latest 8 products

    context = {
        "categories": categories,
        "products": products,
    }
    return render(request, "store/home.html", context)


# ==========================
#  CATEGORY DETAIL VIEW
# ==========================
def category_detail(request, slug):
    """
    Displays products belonging to a specific category.
    """
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()

    context = {
        "category": category,
        "products": products,
    }
    return render(request, "store/category_detail.html", context)


# ==========================
#  PRODUCT LIST VIEW
# ==========================
def product_list(request):
    """
    Displays all products in the store.
    """
    products = Product.objects.all()
    return render(request, "store/product_list.html", {"products": products})


# ==========================
#  PRODUCT DETAIL VIEW
# ==========================
def product_detail(request, slug):
    """
    Displays details of a single product.
    """
    product = get_object_or_404(Product, slug=slug)
    return render(request, "store/product_detail.html", {"product": product})


# ----------------------
# Add product to cart
# ----------------------
@require_http_methods(["POST"])
def cart_add(request, product_id):
    """
    Add a product to the cart or update quantity.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get("quantity", 1))
    cart.add(product=product, quantity=quantity)
    return redirect("cart_detail")


# ----------------------
# Remove product from cart
# ----------------------
def cart_remove(request, product_id):
    """
    Remove product from cart entirely.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect("cart_detail")


# ----------------------
# Update quantity via POST
# ----------------------
@require_POST
def cart_update(request, product_id):
    """
    Update cart quantity (expects form field 'quantity' in POST).
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    try:
        qty = int(request.POST.get("quantity", 0))
    except ValueError:
        qty = 0
    cart.update(product, qty)
    return redirect("cart_detail")


# ----------------------
# View cart (card layout)
# ----------------------
def cart_detail(request):
    """
    Display all cart items.
    """
    cart = Cart(request)
    return render(request, "store/cart.html", {
        "cart": cart,               # pass the full Cart object
        "total": cart.get_total_price(),
    })



# ----------------------
# Checkout (simple)
# ----------------------
# ----------------------
# Checkout (with database saving)
# ----------------------
@require_POST
def checkout(request):
    """
    Create an Order record in the database, store items as OrderItems,
    clear the cart, and show thank-you page.
    """
    cart = Cart(request)
    items = list(cart)
    total = cart.get_total_price()

    # Get user info
    if request.user.is_authenticated:
        user = request.user
        full_name = user.get_full_name() or user.username
        email = user.email
    else:
        user = None
        full_name = request.POST.get("full_name", "Guest")
        email = request.POST.get("email", "")

    address = request.POST.get("address", "")

    # ✅ Create Order
    from .models import Order, OrderItem
    order = Order.objects.create(
        user=user,
        full_name=full_name,
        email=email,
        address=address,
        total=total,
    )

    # ✅ Create OrderItems
    for item in items:
        OrderItem.objects.create(
            order=order,
            product=item["product"],
            price=item["price"],
            quantity=item["quantity"],
        )

    # ✅ Clear cart
    cart.clear()

    return render(request, "store/thankyou.html", {"order": order})


# -------------------------
# Signup view (register)
# -------------------------
def signup(request):
    """
    Handles user registration.
    Logs in the user automatically on success.
    """
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
        else:
            print("Signup form errors:", form.errors)
    else:
        form = SignUpForm()

    return render(request, "store/signup.html", {"form": form})


# -------------------------
# Simple account page
# -------------------------
@login_required
def account(request):
    """
    Display the user's account details and their past orders.
    """
    from .models import Order
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, "store/account.html", {"orders": orders})

