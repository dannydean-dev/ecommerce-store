from django.contrib import admin
from django.utils.html import format_html

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ["product", "quantity", "price", "total_price"]
    
    def total_price(self, obj):
        if obj.price and obj.quantity:
            return obj.price * obj.quantity
        return 0
    total_price.short_description = "Total"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["order_number", "user", "status", "payment_status", "total_amount", "created_at"]
    list_filter = ["status", "payment_status", "payment_method", "created_at"]
    search_fields = ["order_number", "user__username", "user__email", "tracking_number"]
    readonly_fields = ["order_number", "created_at", "updated_at"]
    inlines = [OrderItemInline]
    
    fieldsets = (
        ("Order Information", {
            "fields": ("order_number", "user", "status", "created_at", "updated_at")
        }),
        ("Payment", {
            "fields": ("payment_status", "payment_method", "payment_id")
        }),
        ("Financial Details", {
            "fields": ("subtotal", "tax_amount", "shipping_cost", "discount_amount", "total_amount")
        }),
        ("Shipping", {
            "fields": ("tracking_number", "notes"),
            "classes": ("collapse",)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related("user")


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ["order", "product", "quantity", "price", "total_price", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["order__order_number", "product__title"]
    readonly_fields = ["created_at"]
    
    def total_price(self, obj):
        if obj.price and obj.quantity:
            return obj.price * obj.quantity
        return 0
    total_price.short_description = "Total"
