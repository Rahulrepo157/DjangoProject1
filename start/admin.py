from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Material

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("name", "designation", "yield_strength", "uts", "elongation", "hardness_hb")
    search_fields = ("name", "designation")

