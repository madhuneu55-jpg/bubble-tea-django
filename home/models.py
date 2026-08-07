from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):

    name = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.name



class Product(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    name = models.CharField(
        max_length=200
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to="products/"
    )

    available = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.name



class Order(models.Model):

    # Customer who placed the order
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )


    STATUS_CHOICES = (

        ("Pending", "Pending"),

        ("Preparing", "Preparing"),

        ("Ready", "Ready"),

        ("Delivered", "Delivered"),

    )


    customer_name = models.CharField(
        max_length=100
    )


    phone = models.CharField(
        max_length=20
    )


    email = models.EmailField()


    address = models.TextField()


    total_price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )


    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"



class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )


    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )


    quantity = models.PositiveIntegerField()


    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )


    def __str__(self):
        return f"{self.product.name} x {self.quantity}"