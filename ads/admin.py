from django.contrib import admin
from .models import Ad, Review

# Register your models here.


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "author", "created_at")
    search_fields = ("title", "description")
    list_filter = ("created_at",)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "author", "ad", "created_at")
    search_fields = ("text",)
    list_filter = ("created_at",)
