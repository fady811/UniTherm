from rest_framework import views
from rest_framework.response import Response
from accounts.permissions import IsAdminOrSuperAdmin
from products.models import Product, Category
from inquiries.models import Inquiry
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

User = get_user_model()


class DashboardAnalyticsView(views.APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        now = timezone.now()
        last_30_days = now - timedelta(days=30)
        prev_30_days = now - timedelta(days=60)

        # Products stats
        total_products = Product.objects.count()
        active_products = Product.objects.filter(is_active=True).count()
        featured_products = Product.objects.filter(is_featured=True).count()

        categories = Category.objects.all()
        products_by_category = [
            {"category": cat.name, "count": cat.products.count()} for cat in categories
        ]

        # Inquiries stats
        total_inquiries = Inquiry.objects.count()
        new_inquiries = Inquiry.objects.filter(status='new').count()
        in_progress_inquiries = Inquiry.objects.filter(status='in_progress').count()
        responded_inquiries = Inquiry.objects.filter(status='responded').count()
        closed_inquiries = Inquiry.objects.filter(status='closed').count()

        inquiries_this_month = Inquiry.objects.filter(created_at__gte=last_30_days).count()
        inquiries_last_month = Inquiry.objects.filter(
            created_at__gte=prev_30_days,
            created_at__lt=last_30_days
        ).count()

        # Users and content
        total_admins = User.objects.count()

        return Response({
            "products": {
                "total": total_products,
                "active": active_products,
                "featured": featured_products,
                "by_category": products_by_category
            },
            "inquiries": {
                "total": total_inquiries,
                "new": new_inquiries,
                "in_progress": in_progress_inquiries,
                "responded": responded_inquiries,
                "closed": closed_inquiries,
                "this_month": inquiries_this_month,
                "last_month": inquiries_last_month
            },
            "users": {
                "total_admins": total_admins
            }
        })

