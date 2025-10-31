from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .cart import Cart

# ==============================
#  ADD TO CART VIEW
# ==============================
def cart_add(request, product_id):
    """
    Adds a selected product to the user's cart.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product, quantity=1)
    return redirect('cart_detail')


# ==============================
#  REMOVE FROM CART VIEW
# ==============================
def cart_remove(request, product_id):
    """
    Removes a specific product from the user's cart.
    """
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')


# ==============================
#  CART DETAIL PAGE
# ==============================
def cart_detail(request):
    """
    Displays all items currently in the cart.
    """
    cart = Cart(request)
    return render(request, 'store/cart_detail.html', {'cart': cart})
