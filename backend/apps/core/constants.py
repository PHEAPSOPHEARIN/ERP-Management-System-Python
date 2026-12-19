"""
Application-wide constants.
"""

# User roles
class UserRoles:
    ADMIN = 'admin'
    MANAGER = 'manager'
    EMPLOYEE = 'employee'
    VIEWER = 'viewer'

    CHOICES = (
        (ADMIN, 'Administrator'),
        (MANAGER, 'Manager'),
        (EMPLOYEE, 'Employee'),
        (VIEWER, 'Viewer'),
    )

# Employment status
class EmploymentStatus:
    ACTIVE = 'active'
    ON_LEAVE = 'on_leave'
    TERMINATED = 'terminated'
    RESIGNED = 'resigned'

    CHOICES = (
        (ACTIVE, 'Active'),
        (ON_LEAVE, 'On Leave'),
        (TERMINATED, 'Terminated'),
        (RESIGNED, 'Resigned'),
    )

# Order status
class OrderStatus:
    DRAFT = 'draft'
    PENDING = 'pending'
    CONFIRMED = 'confirmed'
    PROCESSING = 'processing'
    SHIPPED = 'shipped'
    DELIVERED = 'delivered'
    CANCELLED = 'cancelled'

    CHOICES = (
        (DRAFT, 'Draft'),
        (PENDING, 'Pending'),
        (CONFIRMED, 'Confirmed'),
        (PROCESSING, 'Processing'),
        (SHIPPED, 'Shipped'),
        (DELIVERED, 'Delivered'),
        (CANCELLED, 'Cancelled'),
    )

# Payment status
class PaymentStatus:
    UNPAID = 'unpaid'
    PARTIAL = 'partial'
    PAID = 'paid'
    REFUNDED = 'refunded'

    CHOICES = (
        (UNPAID, 'Unpaid'),
        (PARTIAL, 'Partially Paid'),
        (PAID, 'Paid'),
        (REFUNDED, 'Refunded'),
    )

# Stock movement types
class StockMovementType:
    IN = 'in'
    OUT = 'out'
    TRANSFER = 'transfer'
    ADJUSTMENT = 'adjustment'

    CHOICES = (
        (IN, 'Stock In'),
        (OUT, 'Stock Out'),
        (TRANSFER, 'Transfer'),
        (ADJUSTMENT, 'Adjustment'),
    )
