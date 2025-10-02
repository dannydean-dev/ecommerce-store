from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Address, User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ["username", "email", "first_name", "last_name", "is_staff", "is_active", "date_joined"]
    list_filter = ["is_staff", "is_active", "is_superuser", "date_joined", "gender"]
    search_fields = ["username", "first_name", "last_name", "email"]
    ordering = ["-date_joined"]
    
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Personal info", {
            "fields": ("first_name", "last_name", "email", "phone", "avatar", "date_of_birth", "gender")
        }),
        ("Permissions", {
            "fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions"),
        }),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
        ("Preferences", {
            "fields": ("newsletter_subscription", "sms_notifications"),
            "classes": ("collapse",)
        }),
    )
    
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "password1", "password2"),
        }),
    )


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ["user", "address_type", "first_name", "last_name", "city", "state_province", "is_default", "created_at"]
    list_filter = ["address_type", "is_default", "country", "state_province", "created_at"]
    search_fields = ["user__username", "first_name", "last_name", "city", "address_line_1"]
    readonly_fields = ["created_at", "updated_at"]
    
    fieldsets = (
        ("User", {
            "fields": ("user",)
        }),
        ("Address Type", {
            "fields": ("address_type", "is_default")
        }),
        ("Contact Information", {
            "fields": ("first_name", "last_name", "company", "phone")
        }),
        ("Address Details", {
            "fields": ("address_line_1", "address_line_2", "city", "state_province", "postal_code", "country")
        }),
        ("Additional Information", {
            "fields": ("instructions",),
            "classes": ("collapse",)
        }),
        ("Metadata", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        }),
    )
