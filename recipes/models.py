
"""Database models for the Community Recipe Sharing Platform."""

from django.conf import settings
from django.db import models


class Category(models.Model):
    """Organise recipes into reusable food categories."""

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Recipe(models.Model):
    """Store user-submitted recipes and their related information."""

    # Remove associated recipes when their author is deleted.
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="recipes"
    )

    # Prevent deletion of categories that contain existing recipes.
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="recipes"
    )

    # Core recipe content.
    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField()
    instructions = models.TextField()

    # Preparation information.
    cooking_time = models.PositiveIntegerField()
    servings = models.PositiveIntegerField()

    # Automatically maintain creation and modification timestamps.
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Display the most recently created recipes first.
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
