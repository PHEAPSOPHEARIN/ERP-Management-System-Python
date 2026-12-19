from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductCategoryViewSet, ProductViewSet

router = DefaultRouter()
router.register('categories', ProductCategoryViewSet)
router.register('', ProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
