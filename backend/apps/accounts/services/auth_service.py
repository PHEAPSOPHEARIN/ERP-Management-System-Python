"""
Authentication service containing business logic for auth operations.
"""
from typing import Dict, Optional
from django.contrib.auth import authenticate
from django.db import transaction
from rest_framework_simplejwt.tokens import RefreshToken
from apps.accounts.models import User
from apps.core.exceptions import BusinessLogicException


class AuthService:
    """Service for authentication operations."""
    
    @staticmethod
    def login(username: str, password: str) -> Dict:
        """
        Authenticate user and return tokens.
        
        Args:
            username: Username or email
            password: User password
            
        Returns:
            Dict with access and refresh tokens
            
        Raises:
            BusinessLogicException: If credentials are invalid
        """
        user = authenticate(username=username, password=password)
        
        if user is None:
            raise BusinessLogicException('Invalid credentials')
        
        if not user.is_active:
            raise BusinessLogicException('User account is disabled')
        
        refresh = RefreshToken.for_user(user)
        
        return {
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.role,
                'full_name': user.full_name,
            }
        }
    
    @staticmethod
    @transaction.atomic
    def register(user_data: Dict) -> User:
        """
        Register a new user.
        
        Args:
            user_data: Dictionary containing user information
            
        Returns:
            Created User instance
            
        Raises:
            BusinessLogicException: If user already exists
        """
        if User.objects.filter(username=user_data['username']).exists():
            raise BusinessLogicException('Username already exists')
        
        if User.objects.filter(email=user_data['email']).exists():
            raise BusinessLogicException('Email already exists')
        
        user = User.objects.create_user(**user_data)
        return user
    
    @staticmethod
    def change_password(user: User, old_password: str, new_password: str) -> None:
        """
        Change user password.
        
        Args:
            user: User instance
            old_password: Current password
            new_password: New password
            
        Raises:
            BusinessLogicException: If old password is incorrect
        """
        if not user.check_password(old_password):
            raise BusinessLogicException('Current password is incorrect')
        
        user.set_password(new_password)
        user.save(update_fields=['password'])
