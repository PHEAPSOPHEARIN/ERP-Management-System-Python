from django.db import models
from apps.core.models import TimeStampedModel, AddressModel

class Employee(TimeStampedModel, AddressModel):
    """Employee model for HR management"""
    EMPLOYMENT_STATUS = (
        ('active', 'Active'),
        ('on_leave', 'On Leave'),
        ('terminated', 'Terminated'),
        ('resigned', 'Resigned'),
    )
    
    EMPLOYMENT_TYPE = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('intern', 'Intern'),
    )
    
    # Personal Information
    employee_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    date_of_birth = models.DateField(null=True, blank=True)
    
    # Employment Information
    department = models.ForeignKey('departments.Department', on_delete=models.SET_NULL, null=True, related_name='employees')
    position = models.CharField(max_length=100)
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_TYPE, default='full_time')
    employment_status = models.CharField(max_length=20, choices=EMPLOYMENT_STATUS, default='active')
    hire_date = models.DateField()
    termination_date = models.DateField(null=True, blank=True)
    
    # Compensation
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Additional Information
    emergency_contact_name = models.CharField(max_length=100, blank=True)
    emergency_contact_phone = models.CharField(max_length=20, blank=True)
    notes = models.TextField(blank=True)
    
    # Link to User Account
    user = models.OneToOneField('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='employee_profile')

    def __str__(self):
        return f"{self.employee_id} - {self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['employee_id']),
            models.Index(fields=['email']),
        ]
