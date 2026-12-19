from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SalesOrderViewSet, SalesOrderItemViewSet

router = DefaultRouter()
router.register('orders', SalesOrderViewSet)
router.register('order-items', SalesOrderItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
