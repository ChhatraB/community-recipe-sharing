
"""Views for recipe browsing, management and user interactions."""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Recipe, Category
from .forms import RecipeForm


def home(request):
    """Display available recipes and categories to all visitors."""

    recipes = Recipe.objects.all()
    categories = Category.objects.all()

    context = {
        'recipes': recipes,
        'categories': categories,
    }

    return render(request, 'recipes/home.html', context)


def recipe_detail(request, pk):
    """Display an individual recipe or return a 404 response."""

    recipe = get_object_or_404(Recipe, pk=pk)

    context = {
        'recipe': recipe,
    }

    return render(request, 'recipes/recipe_detail.html', context)


@login_required
def recipe_create(request):
    """Allow authenticated users to create and publish recipes."""

    if request.method == 'POST':
        form = RecipeForm(request.POST)

        if form.is_valid():
            # Assign ownership using the authenticated user.
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()

            # Confirm successful creation before redirecting.
            messages.success(request, "Recipe created successfully.")
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()

    # Display the form with validation errors when necessary.
    return render(request, 'recipes/recipe_form.html', {
        'form': form
    })


@login_required
def recipe_edit(request, pk):
    """Allow recipe authors to update their own recipes."""

    # Restrict access to the authenticated recipe owner.
    recipe = get_object_or_404(
        Recipe, pk=pk, author=request.user
    )

    if request.method == 'POST':
        form = RecipeForm(request.POST, instance=recipe)

        if form.is_valid():
            form.save()
            messages.success(request, "Recipe updated successfully.")
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        # Populate the form with the existing recipe information.
        form = RecipeForm(instance=recipe)

    context = {
        'form': form,
        'recipe': recipe,
    }

    return render(request, 'recipes/recipe_form.html', context)


@login_required
def recipe_delete(request, pk):
    """Allow recipe authors to delete their own recipes safely."""

    # Prevent users from deleting recipes owned by other members.
    recipe = get_object_or_404(
        Recipe, pk=pk, author=request.user
    )

    # Only a POST request can perform the deletion.
    if request.method == 'POST':
        recipe.delete()
        messages.success(request, "Recipe deleted successfully.")
        return redirect('home')

    # Display a confirmation page before any destructive action.
    context = {
        'recipe': recipe,
    }

    return render(
        request,
        'recipes/recipe_confirm_delete.html',
        context
    )
