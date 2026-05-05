from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PublicCategoryViewSet,
    PublicProductViewSet,
    AdminCategoryViewSet,
    AdminProductViewSet,
    AdminProductImageViewSet
)

public_router = DefaultRouter()
public_router.register(r'products', PublicProductViewSet, basename='public-products')
public_router.register(r'categories', PublicCategoryViewSet, basename='public-categories')

admin_router = DefaultRouter()
admin_router.register(r'categories', AdminCategoryViewSet, basename='admin-categories')
admin_router.register(r'products', AdminProductViewSet, basename='admin-products')

# Nested router for product images: /admin/products/<id>/images/
# Doing a simple manual URL routing for nested instead of a nested router package
urlpatterns = [
    path('', include(public_router.urls)),
    path('admin/', include(admin_router.urls)),
    path('admin/products/<int:product_pk>/images/', AdminProductImageViewSet.as_view({'get': 'list', 'post': 'create'}), name='admin-product-images-list'),
    path('admin/products/<int:product_pk>/images/<int:pk>/', AdminProductImageViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}), name='admin-product-images-detail'),
]
