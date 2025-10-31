# --- Import necessary Django modules ---
from django.db import models          # Used to define database models (tables)
from django.contrib.auth import get_user_model  # Allows linking orders to registered users
from decimal import Decimal           # Used for handling prices and totals accurately
from django.utils.text import slugify

# Get the default User model (the built-in Django user)
User = get_user_model()


# ==========================
#  CATEGORY MODEL
# ==========================
class Category(models.Model):
    """
    Represents a product category (e.g., Consoles, Accessories, Games).
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


# ==========================
#  PRODUCT MODEL
# ==========================
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# ==========================
#  ORDER MODEL
# ==========================
class Order(models.Model):
    """
    Represents a customer’s order (when they checkout).
    """
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('PROCESSING', 'Processing'),
        ('SHIPPED', 'Shipped'),
        ('COMPLETED', 'Completed'),
    ]

    user = models.ForeignKey(
        User,                     # Link to the user who placed the order
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    full_name = models.CharField(max_length=200)  # Customer’s full name
    email = models.EmailField()                   # Customer’s email
    address = models.TextField()                  # Shipping address
    created_at = models.DateTimeField(auto_now_add=True)  # Date when order was placed
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='PENDING'
    )  # Order status
    total = models.DecimalField(
        max_digits=10, decimal_places=2, default=Decimal('0.00')
    )  # Total cost of the order

    def __str__(self):
        # Example: Order #5 - Collins Mwangi
        return f"Order #{self.pk} - {self.full_name}"


# ==========================
#  ORDER ITEM MODEL
# ==========================
class OrderItem(models.Model):
    """
    Represents a single item (product) inside an order.
    Example: 2 × Redmi Note 13 @ Ksh 20,000
    """
    order = models.ForeignKey(
        Order, related_name='items', on_delete=models.CASCADE
    )  # Link each item to a specific order
    product = models.ForeignKey(
        Product, on_delete=models.SET_NULL, null=True
    )  # Which product was purchased
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price per unit at time of purchase
    quantity = models.PositiveIntegerField(default=1)             # Quantity purchased

    def get_cost(self):
        """
        Returns the total cost for this line item (price × quantity)
        """
        return self.price * self.quantity
