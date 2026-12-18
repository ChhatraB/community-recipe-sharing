
from django.contrib import admin
from .models import Category, Recipe


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "category",
        "cooking_time",
        "servings",
        "created_at",
    )
    list_filter = ("category", "created_at")
    search_fields = ("title", "ingredients")
    ordering = ("-created_at",)
