# --- Import Django’s admin module ---
from django.contrib import admin

# --- Import our models from models.py ---
from .models import Category, Product, Order, OrderItem


# ==========================
#  CATEGORY ADMIN CONFIGURATION
# ==========================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    This controls how categories appear in the admin dashboard.
    """
    list_display = ('name', 'slug')  # Columns to show in the list
    prepopulated_fields = {'slug': ('name',)}  # Auto-fill slug from name


# ==========================
#  PRODUCT ADMIN CONFIGURATION
# ==========================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Customizes how products appear in admin.
    """
    list_display = ('name', 'category', 'price', 'stock', 'created_at')
    list_filter = ('category',)  # Adds a sidebar filter by category
    search_fields = ('name', 'description')  # Adds search bar for product name or description
    prepopulated_fields = {'slug': ('name',)}  # Auto-generate slug from name


# ==========================
#  ORDER ITEM INLINE (for viewing items inside an order)
# ==========================
class OrderItemInline(admin.TabularInline):
    """
    Displays order items inline when viewing an order.
    """
    model = OrderItem
    extra = 0  # Don’t show extra empty forms


# ==========================
#  ORDER ADMIN CONFIGURATION
# ==========================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Customizes how orders appear in admin.
    """
    list_display = ('id', 'full_name', 'email', 'status', 'created_at', 'total')
    list_filter = ('status', 'created_at')  # Filter by status or date
    search_fields = ('full_name', 'email', 'address')
    inlines = [OrderItemInline]  # Show order items inside order page


# ==========================
#  ORDER ITEM ADMIN (optional)
# ==========================
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """
    Displays individual order items (useful for reports).
    """
    list_display = ('order', 'product', 'price', 'quantity')
