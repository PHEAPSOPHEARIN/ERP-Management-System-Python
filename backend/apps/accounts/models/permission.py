"""
Permission model for granular access control.
"""
from django.db import models


class Permission(models.Model):
    """Permission model."""
    
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50, unique=True)
    module = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'permissions'
        ordering = ['module', 'name']

    def __str__(self):
        return f"{self.module}.{self.code}"
