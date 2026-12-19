"""
Custom permission classes.
"""
from rest_framework import permissions


class IsAdminUser(permissions.BasePermission):
    """Allow access only to admin users."""
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'


class IsManagerOrAdmin(permissions.BasePermission):
    """Allow access to managers and admins."""
    
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.role in ['admin', 'manager']
        )


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Allow write access only to the owner."""
    
    def has_object_permission(self, request, view, obj):
        # Read permissions for everyone
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions only for owner
        return obj.created_by == request.user if hasattr(obj, 'created_by') else False


class IsActiveUser(permissions.BasePermission):
    """Allow access only to active users."""
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_active
