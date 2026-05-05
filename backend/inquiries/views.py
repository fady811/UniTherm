from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Inquiry
from .serializers import InquirySerializer, AdminInquirySerializer
from accounts.permissions import IsAdminOrSuperAdmin, IsSuperAdmin

class PublicInquiryViewSet(viewsets.GenericViewSet, viewsets.mixins.CreateModelMixin):
    queryset = Inquiry.objects.all()
    serializer_class = InquirySerializer
    permission_classes = [AllowAny]

class AdminInquiryViewSet(viewsets.ModelViewSet):
    queryset = Inquiry.objects.all()
    serializer_class = AdminInquirySerializer
    permission_classes = [IsAdminOrSuperAdmin]

    def get_queryset(self):
        queryset = super().get_queryset()
        status_filter = self.request.query_params.get('status')
        search = self.request.query_params.get('search')

        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if search:
            queryset = queryset.filter(email__icontains=search) | queryset.filter(full_name__icontains=search)
        
        return queryset

    def destroy(self, request, *args, **kwargs):
        if request.user.role != 'super_admin':
            return Response(status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)
