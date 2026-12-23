
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Recipe, Category
from .forms import RecipeForm


def home(request):
    recipes = Recipe.objects.all()
    categories = Category.objects.all()

    context = {
        'recipes': recipes,
        'categories': categories,
    }

    return render(request, 'recipes/home.html', context)


def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)

    context = {
        'recipe': recipe,
    }

    return render(request, 'recipes/recipe_detail.html', context)


@login_required
def recipe_create(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST)

        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            messages.success(request, "Recipe created successfully.")
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()

    return render(request, 'recipes/recipe_form.html', {
        'form': form
    })


@login_required
def recipe_edit(request, pk):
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
        form = RecipeForm(instance=recipe)

    context = {
        'form': form,
        'recipe': recipe,
    }

    return render(request, 'recipes/recipe_form.html', context)


@login_required
def recipe_delete(request, pk):
    recipe = get_object_or_404(
        Recipe, pk=pk, author=request.user
    )

    if request.method == 'POST':
        recipe.delete()
        messages.success(request, "Recipe deleted successfully.")
        return redirect('home')

    context = {
        'recipe': recipe,
    }

    return render(
        request,
        'recipes/recipe_confirm_delete.html',
        context
    )
