"""
User model.
"""
from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.core.constants import UserRoles


class User(AbstractUser):
    """Custom User model for ERP system"""
    
    role = models.CharField(max_length=20, choices=UserRoles.CHOICES, default=UserRoles.EMPLOYEE)
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['username']),
        ]

    def __str__(self):
        return self.username

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username

    def is_admin(self):
        return self.role == UserRoles.ADMIN

    def is_manager(self):
        return self.role in [UserRoles.ADMIN, UserRoles.MANAGER]
