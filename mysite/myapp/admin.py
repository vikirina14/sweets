from django.contrib import admin
from .models import Category, Recipe

# Регистрируем категорию
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']  # Колонки в таблице
    search_fields = ['name']                 # Поле для поиска

# Регистрируем рецепт
@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'prep_time', 'cook_time', 'is_published', 'created_at']
    list_filter = ['category', 'is_published']   # Фильтры в боковой панели админки
    search_fields = ['title', 'ingredients']     # Поиск по названию и ингредиентам
    list_editable = ['is_published']             # Можно менять галочку "Опубликовано" прямо в списке