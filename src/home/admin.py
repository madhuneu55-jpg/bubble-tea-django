from django.contrib import admin

from .models import Category, Product, Order, OrderItem



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
    )

    search_fields = (
        "name",
    )




@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "image_preview",
        "name",
        "category",
        "price",
        "available",
    )


    list_filter = (
        "category",
        "available",
    )


    search_fields = (
        "name",
    )


    def image_preview(self, obj):

        if obj.image:

            return f"🧋 {obj.image.name}"

        return "No Image"


    image_preview.short_description = "Image"






@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "customer_name",
        "phone",
        "total_price",
        "status",
        "created_at",
    )


    search_fields = (
        "customer_name",
        "phone",
    )


    list_filter = (
        "status",
        "created_at",
    )






@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "product",
        "quantity",
        "price",
    )


    search_fields = (
        "product__name",
        "order__customer_name",
    )
