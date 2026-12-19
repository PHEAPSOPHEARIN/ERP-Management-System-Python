from django.db import models
from apps.core.models import TimeStampedModel

class Department(TimeStampedModel):
    """Department model for organizational structure"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    manager = models.ForeignKey('employees.Employee', on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_departments')
    parent_department = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='sub_departments')
    is_active = models.BooleanField(default=True)
    budget = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.name

    @property
    def employee_count(self):
        return self.employees.filter(employment_status='active').count()

    class Meta:
        ordering = ['name']
