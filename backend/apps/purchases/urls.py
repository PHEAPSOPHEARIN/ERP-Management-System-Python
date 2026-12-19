from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PurchaseOrderViewSet, PurchaseOrderItemViewSet

router = DefaultRouter()
router.register('orders', PurchaseOrderViewSet)
router.register('order-items', PurchaseOrderItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
