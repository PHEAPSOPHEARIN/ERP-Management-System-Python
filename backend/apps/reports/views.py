from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import timedelta

class DashboardStatsView(APIView):
    """Get dashboard statistics"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        from apps.inventory.models import Product
        from apps.sales.models import SalesOrder
        from apps.purchases.models import PurchaseOrder
        from apps.employees.models import Employee
        
        today = timezone.now().date()
        this_month = today.replace(day=1)
        
        stats = {
            'products': {
                'total': Product.objects.filter(is_active=True).count(),
                'low_stock': Product.objects.filter(quantity_in_stock__lte=models.F('reorder_level')).count(),
            },
            'sales': {
                'total_orders': SalesOrder.objects.count(),
                'pending_orders': SalesOrder.objects.filter(status='pending').count(),
                'this_month_revenue': SalesOrder.objects.filter(
                    order_date__gte=this_month
                ).aggregate(total=Sum('total'))['total'] or 0,
            },
            'purchases': {
                'total_orders': PurchaseOrder.objects.count(),
                'pending_orders': PurchaseOrder.objects.filter(status='pending').count(),
            },
            'employees': {
                'total': Employee.objects.filter(employment_status='active').count(),
            }
        }
        
        return Response(stats)

class SalesReportView(APIView):
    """Sales report with date filters"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        from apps.sales.models import SalesOrder
        
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        queryset = SalesOrder.objects.all()
        
        if start_date:
            queryset = queryset.filter(order_date__gte=start_date)
        if end_date:
            queryset = queryset.filter(order_date__lte=end_date)
        
        report = {
            'total_orders': queryset.count(),
            'total_revenue': queryset.aggregate(total=Sum('total'))['total'] or 0,
            'average_order_value': queryset.aggregate(avg=Avg('total'))['avg'] or 0,
            'by_status': queryset.values('status').annotate(
                count=Count('id'),
                revenue=Sum('total')
            ),
        }
        
        return Response(report)

class InventoryReportView(APIView):
    """Inventory valuation report"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        from apps.inventory.models import Product
        
        products = Product.objects.filter(is_active=True)
        
        report = {
            'total_products': products.count(),
            'total_value': sum(p.quantity_in_stock * p.unit_price for p in products),
            'low_stock_items': products.filter(
                quantity_in_stock__lte=models.F('reorder_level')
            ).count(),
            'out_of_stock': products.filter(quantity_in_stock=0).count(),
        }
        
        return Response(report)
