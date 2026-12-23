
"""Forms and input validation for recipe creation and editing."""

from django import forms
from .models import Recipe


class RecipeForm(forms.ModelForm):
    """Provide validated fields for creating and updating recipes."""

    # Require a positive cooking duration in minutes.
    cooking_time = forms.IntegerField(
        min_value=1,
        label="Cooking time (minutes)"
    )

    # Prevent zero or negative serving quantities.
    servings = forms.IntegerField(
        min_value=1,
        label="Servings"
    )

    class Meta:
        model = Recipe

        # Expose only fields that users are permitted to modify.
        # Recipe ownership is assigned securely in the backend view.
        fields = [
            'title',
            'description',
            'category',
            'ingredients',
            'instructions',
            'cooking_time',
            'servings',
        ]
