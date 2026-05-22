from django.shortcuts import render, get_object_or_404
from .models import Recipe

def index(request):
    all_recipes = Recipe.objects.filter(is_published=True)
    cakes = all_recipes.filter(category__name='Торты')
    cookie_recipes = all_recipes.filter(category__name='Печенье')
    pastries = all_recipes.filter(category__name='Выпечка')  # НОВОЕ
    
    return render(request, 'myapp/index.html', {
        'cakes': cakes,
        'cookie_recipes': cookie_recipes,
        'pastries': pastries  # НОВОЕ
    })

def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    
    # Чистим пустые строки
    ingredients_list = [line.strip() for line in recipe.ingredients.splitlines() if line.strip()]
    instructions_raw = [line.strip() for line in recipe.instructions.splitlines() if line.strip()]
    
    # Разделяем инструкции на заголовки и шаги
    instructions_processed = []
    step_num = 1
    
    for line in instructions_raw:
        # Считаем заголовком строки, которые заканчиваются на ":" или написаны КАПСОМ
        if line.endswith(':') or (line.isupper() and len(line) < 40):
            instructions_processed.append({'is_header': True, 'text': line})
        else:
            instructions_processed.append({
                'is_header': False, 
                'text': line, 
                'step_num': step_num
            })
            step_num += 1
            
    return render(request, 'myapp/recipe_detail.html', {
        'recipe': recipe,
        'ingredients_list': ingredients_list,
        'instructions_processed': instructions_processed
    })