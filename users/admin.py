from django.contrib import admin
from django.contrib.auth import get_user_model

# Register your models here.
User = get_user_model()


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "email",
        "first_name",
        "last_name",
        "role",
        "is_staff",
        "is_active",
    )
    search_fields = ("email", "first_name", "last_name", "phone")
    list_filter = ("role", "is_staff", "is_active")
    ordering = ("id",)
