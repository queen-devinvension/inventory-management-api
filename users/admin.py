from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin


class CustomUserAdmin(UserAdmin):
    list_display = ("email", "name", "user_type", "is_staff")
    list_filter = ("user_type", "is_staff", "is_superuser", "is_active")
    search_fields = ("email", "name")
    ordering = ("email",)

    fieldsets = UserAdmin.fieldsets + (
        (None, {"fields": ("user_type", "phone_no", "dob")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("name", "email", "user_type", "phone_no")}),
    )


admin.site.register(User, CustomUserAdmin)
