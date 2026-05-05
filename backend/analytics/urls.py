from django.urls import path
from .views import DashboardAnalyticsView

urlpatterns = [
    path('admin/analytics/dashboard/', DashboardAnalyticsView.as_view(), name='admin-analytics-dashboard'),
]
