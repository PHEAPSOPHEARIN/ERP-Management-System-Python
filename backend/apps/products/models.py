from django.db import models
from apps.core.models import TimeStampedModel

class ProductCategory(TimeStampedModel):
    """Product Category Model"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    parent_category = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subcategories')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Product Categories'

class Product(TimeStampedModel):
    """Enhanced Product Model"""
    # Basic Information
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=50, unique=True)
    barcode = models.CharField(max_length=100, blank=True, unique=True, null=True)
    category = models.ForeignKey(ProductCategory, on_delete=models.SET_NULL, null=True, related_name='products')
    description = models.TextField(blank=True)
    
    # Pricing
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # Inventory
    unit_of_measure = models.CharField(max_length=50, default='PCS')
    minimum_stock_level = models.IntegerField(default=10)
    maximum_stock_level = models.IntegerField(default=1000)
    
    # Additional Info
    manufacturer = models.CharField(max_length=200, blank=True)
    brand = models.CharField(max_length=100, blank=True)
    weight = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    dimensions = models.CharField(max_length=100, blank=True)
    
    # Images
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sku} - {self.name}"

    @property
    def profit_margin(self):
        if self.selling_price and self.cost_price:
            return ((self.selling_price - self.cost_price) / self.selling_price) * 100
        return 0

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['sku']),
            models.Index(fields=['barcode']),
        ]
