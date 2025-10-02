from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Product, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "parent_category", "product_count", "created_at"]
    list_filter = ["parent_category", "created_at"]
    search_fields = ["name", "description"]
    prepopulated_fields = {"slug": ["name"]}
    fields = ["name", "image", "slug", "description", "parent_category"]
    readonly_fields = ["created_at", "updated_at"]
    
    def product_count(self, obj):
        return obj.products.count()
    product_count.short_description = "Products"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["title", "sku", "price", "compare_price", "stock_quantity", "status", "categories", "rating", "created_at"]
    list_filter = ["status", "categories", "created_at", "updated_at"]
    search_fields = ["title", "sku", "description"]
    prepopulated_fields = {"slug": ["title"]}
    readonly_fields = ["created_at", "updated_at", "rating"]
    fieldsets = (
        ("Basic Information", {
            "fields": ("title", "slug", "categories", "image", "summary", "description")
        }),
        ("Pricing", {
            "fields": ("price", "compare_price")
        }),
        ("Inventory", {
            "fields": ("sku", "stock_quantity", "status")
        }),
        ("Physical Properties", {
            "fields": ("weight", "dimensions"),
            "classes": ("collapse",)
        }),
        ("Metadata", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        }),
    )
    
    def rating(self, obj):
        avg_rating = obj.get_average_rating()
        if avg_rating > 0:
            return format_html(
                '<span style="color: #f39c12;">★</span> {:.1f} ({})',
                avg_rating,
                obj.reviews.count()
            )
        return "No ratings"
    rating.short_description = "Rating"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["product", "user", "rating", "created_at"]
    list_filter = ["rating", "created_at"]
    search_fields = ["product__title", "user__username", "comment"]
    readonly_fields = ["created_at"]
    fields = ["product", "user", "rating", "comment", "created_at"]
