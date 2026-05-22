from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    
    def __str__(self):
        return self.name

class Recipe(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название рецепта")
    description = models.TextField(verbose_name="Описание")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    ingredients = models.TextField(verbose_name="Ингредиенты")
    instructions = models.TextField(verbose_name="Приготовление")
    prep_time = models.IntegerField(help_text="Время подготовки (минуты)", verbose_name="Время подготовки")
    cook_time = models.IntegerField(help_text="Время приготовления (минуты)", verbose_name="Время приготовления")
    servings = models.IntegerField(default=4, verbose_name="Количество порций")
    image = models.ImageField(upload_to='recipes/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата создания")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")
    
    class Meta:
        verbose_name = "Рецепт"
        verbose_name_plural = "Рецепты"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def total_time(self):
        return self.prep_time + self.cook_time