from django import forms
from .models import Recipe


class RecipeForm(forms.ModelForm):
    cooking_time = forms.IntegerField(
        min_value=1,
        label="Cooking time (minutes)"
    )

    servings = forms.IntegerField(
        min_value=1,
        label="Servings"
    )

    class Meta:
        model = Recipe
        fields = [
            'title',
            'description',
            'category',
            'ingredients',
            'instructions',
            'cooking_time',
            'servings',
        ]
