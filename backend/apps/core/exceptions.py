"""
Custom exceptions for the application.
"""
from rest_framework.exceptions import APIException
from rest_framework import status


class BusinessLogicException(APIException):
    """Base exception for business logic errors."""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'A business logic error occurred.'
    default_code = 'business_logic_error'


class InsufficientStockException(BusinessLogicException):
    default_detail = 'Insufficient stock available.'
    default_code = 'insufficient_stock'


class InvalidOperationException(BusinessLogicException):
    default_detail = 'This operation is not allowed.'
    default_code = 'invalid_operation'


class ResourceNotFoundException(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'The requested resource was not found.'
    default_code = 'resource_not_found'


class DuplicateResourceException(BusinessLogicException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = 'A resource with this identifier already exists.'
    default_code = 'duplicate_resource'


class PermissionDeniedException(APIException):
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'You do not have permission to perform this action.'
    default_code = 'permission_denied'
