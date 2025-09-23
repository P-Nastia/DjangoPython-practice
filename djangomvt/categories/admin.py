from django.contrib import admin
from .models import Category

# Register your models here.
# Тут реєструються таблиці, до якоих адмін може мати доступ
admin.site.register(Category)