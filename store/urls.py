from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from store import views as store_views  # use store_views for all custom store logic

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),

    # -----------------------
    # Authentication routes
    # -----------------------
    path('login/', auth_views.LoginView.as_view(template_name='store/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('signup/', store_views.signup, name='signup'),
    path('account/', store_views.account, name='account'),

    # -----------------------
    # Store routes
    # -----------------------
    path('', store_views.home, name='home'),
    path('category/<slug:slug>/', store_views.category_detail, name='category_detail'),
    path('product/<slug:slug>/', store_views.product_detail, name='product_detail'),

    # -----------------------
    # Cart routes (session-based)
    # -----------------------
    path('cart/', store_views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', store_views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', store_views.cart_remove, name='cart_remove'),
    path('cart/update/<int:product_id>/', store_views.cart_update, name='cart_update'),

    # -----------------------
    # Checkout
    # -----------------------
    path('checkout/', store_views.checkout, name='checkout'),
]
