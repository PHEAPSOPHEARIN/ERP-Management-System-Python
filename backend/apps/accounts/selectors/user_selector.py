"""
User selectors for database queries.
Selectors are read-only operations that fetch data.
"""
from typing import Optional, List
from django.db.models import QuerySet, Q
from apps.accounts.models import User


class UserSelector:
    """Selector for User queries."""
    
    @staticmethod
    def get_by_id(user_id: int) -> Optional[User]:
        """Get user by ID."""
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    def get_by_username(username: str) -> Optional[User]:
        """Get user by username."""
        try:
            return User.objects.get(username=username)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        """Get user by email."""
        try:
            return User.objects.get(email=email)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    def get_active_users() -> QuerySet[User]:
        """Get all active users."""
        return User.objects.filter(is_active=True)
    
    @staticmethod
    def get_by_role(role: str) -> QuerySet[User]:
        """Get users by role."""
        return User.objects.filter(role=role, is_active=True)
    
    @staticmethod
    def search_users(query: str) -> QuerySet[User]:
        """Search users by username, email, or name."""
        return User.objects.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        ).filter(is_active=True)
    
    @staticmethod
    def get_user_statistics() -> dict:
        """Get user statistics."""
        return {
            'total': User.objects.count(),
            'active': User.objects.filter(is_active=True).count(),
            'inactive': User.objects.filter(is_active=False).count(),
            'by_role': {
                'admin': User.objects.filter(role='admin').count(),
                'manager': User.objects.filter(role='manager').count(),
                'employee': User.objects.filter(role='employee').count(),
            }
        }
