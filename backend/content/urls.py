from django.urls import path
from .views import (
    PublicPageContentsView, PublicCompanyInfoView, PublicSiteSettingsView,
    AdminPageContentsView, AdminCompanyInfoView, AdminSiteSettingsView
)

urlpatterns = [
    # Public endpoints
    path('content/site-settings/', PublicSiteSettingsView.as_view(), name='public-site-settings'),
    path('content/pages/', PublicPageContentsView.as_view(), name='public-pages'),
    path('content/company-info/', PublicCompanyInfoView.as_view(), name='public-company-info'),

    # Admin endpoints
    path('admin/content/site-settings/', AdminSiteSettingsView.as_view(), name='admin-site-settings'),
    path('admin/content/pages/', AdminPageContentsView.as_view(), name='admin-pages'),
    path('admin/content/company-info/', AdminCompanyInfoView.as_view(), name='admin-company-info'),
]
