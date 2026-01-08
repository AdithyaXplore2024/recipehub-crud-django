from django.shortcuts import render, redirect
from .models import Recipe
from .forms import EditRecipeForm

def home(request):
    recipes = Recipe.objects.all()
    context = {'recipes': recipes}
    return render(request, 'recipes/home.html', context)

def recipe_detail(request, id):
    recipe = Recipe.objects.get(pk=id)
    context = {'recipe': recipe}
    return render(request, 'recipes/recipe-detail.html', context)

def recipe_list(request):
    recipes = Recipe.objects.all()
    context = {'recipes': recipes}
    return render(request, 'recipes/recipe-list.html', context)

def add_recipe(request):
    if request.method == 'POST':
        data = request.POST
        image = request.FILES.get('image-file')
        recipe = Recipe.objects.create(
           title = data['title'],
           servings = data['servings'],
           ingredients = data['ingredients'],
           cooking_time = data['cooking_time'],
           food_size= data['food_size'],
           image = image
        )
        return redirect('home')
    return render(request, 'recipes/add-recipe.html')

def edit_recipe(request, id):
    recipe = Recipe.objects.get(pk=id)
    form = EditRecipeForm(instance=recipe)

    if request.method == 'POST':
        form = EditRecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': form}
    return render(request, 'recipes/edit-recipe.html', context)

def delete_recipe(request, id):
    recipe = Recipe.objects.get(pk=id)
    if request.method == 'POST':
        recipe.delete()
        return redirect('home')
    context = {'recipe': recipe}
    return render(request, 'recipes/delete-recipe.html', context)
