"""
User service for user management operations.
"""
from typing import Dict, Optional
from django.db import transaction
from apps.accounts.models import User
from apps.core.exceptions import ResourceNotFoundException


class UserService:
    """Service for user management."""
    
    @staticmethod
    @transaction.atomic
    def update_profile(user: User, data: Dict) -> User:
        """
        Update user profile.
        
        Args:
            user: User instance
            data: Update data
            
        Returns:
            Updated User instance
        """
        allowed_fields = ['first_name', 'last_name', 'phone', 'avatar']
        
        for field in allowed_fields:
            if field in data:
                setattr(user, field, data[field])
        
        user.save()
        return user
    
    @staticmethod
    @transaction.atomic
    def deactivate_user(user_id: int) -> None:
        """
        Deactivate a user account.
        
        Args:
            user_id: ID of user to deactivate
            
        Raises:
            ResourceNotFoundException: If user not found
        """
        try:
            user = User.objects.get(id=user_id)
            user.is_active = False
            user.save(update_fields=['is_active'])
        except User.DoesNotExist:
            raise ResourceNotFoundException('User not found')
    
    @staticmethod
    @transaction.atomic
    def activate_user(user_id: int) -> None:
        """Activate a user account."""
        try:
            user = User.objects.get(id=user_id)
            user.is_active = True
            user.save(update_fields=['is_active'])
        except User.DoesNotExist:
            raise ResourceNotFoundException('User not found')
