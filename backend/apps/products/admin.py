from django.contrib import admin
from .models import ProductCategory, Product

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'parent_category', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'code']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['sku', 'name', 'category', 'cost_price', 'selling_price', 'is_active']
    list_filter = ['is_active', 'is_featured', 'category', 'created_at']
    search_fields = ['name', 'sku', 'barcode', 'manufacturer', 'brand']
    readonly_fields = ['created_at', 'updated_at']
