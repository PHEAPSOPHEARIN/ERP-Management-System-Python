"""
Utility functions.
"""
import random
import string
from datetime import datetime
from typing import Any, Dict


def generate_unique_code(prefix: str = '', length: int = 8) -> str:
    """Generate a unique code with optional prefix."""
    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
    return f"{prefix}{code}" if prefix else code


def generate_order_number(prefix: str = 'ORD') -> str:
    """Generate order number with timestamp."""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_suffix = ''.join(random.choices(string.digits, k=4))
    return f"{prefix}-{timestamp}-{random_suffix}"


def calculate_percentage(part: float, whole: float) -> float:
    """Calculate percentage."""
    if whole == 0:
        return 0
    return round((part / whole) * 100, 2)


def format_currency(amount: float, currency: str = 'USD') -> str:
    """Format amount as currency."""
    return f"{currency} {amount:,.2f}"


def sanitize_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    """Remove None values from dictionary."""
    return {k: v for k, v in data.items() if v is not None}


def get_client_ip(request) -> str:
    """Get client IP from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip
