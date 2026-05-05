from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PublicInquiryViewSet, AdminInquiryViewSet

public_router = DefaultRouter()
public_router.register(r'inquiries', PublicInquiryViewSet, basename='public-inquiries')

admin_router = DefaultRouter()
admin_router.register(r'inquiries', AdminInquiryViewSet, basename='admin-inquiries')

urlpatterns = [
    path('', include(public_router.urls)),
    path('admin/', include(admin_router.urls)),
]
