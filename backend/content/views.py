from rest_framework import views, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import PageContents, CompanyInfo, SiteSettings
from .serializers import PageContentsSerializer, CompanyInfoSerializer, SiteSettingsSerializer
from accounts.permissions import IsAdminOrSuperAdmin, IsSuperAdmin


class PublicPageContentsView(views.APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        obj, _ = PageContents.objects.get_or_create(pk=1)
        serializer = PageContentsSerializer(obj, context={'request': request})
        return Response(serializer.data)


class PublicCompanyInfoView(views.APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        obj, _ = CompanyInfo.objects.get_or_create(pk=1)
        serializer = CompanyInfoSerializer(obj, context={'request': request})
        return Response(serializer.data)


class PublicSiteSettingsView(views.APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        settings_obj, _ = SiteSettings.objects.get_or_create(pk=1)
        serializer = SiteSettingsSerializer(settings_obj, context={'request': request})
        return Response(serializer.data)


class AdminPageContentsView(views.APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        obj, _ = PageContents.objects.get_or_create(pk=1)
        serializer = PageContentsSerializer(obj, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        obj, _ = PageContents.objects.get_or_create(pk=1)
        serializer = PageContentsSerializer(obj, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminCompanyInfoView(views.APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        obj, _ = CompanyInfo.objects.get_or_create(pk=1)
        serializer = CompanyInfoSerializer(obj, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        obj, _ = CompanyInfo.objects.get_or_create(pk=1)
        serializer = CompanyInfoSerializer(obj, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminSiteSettingsView(views.APIView):
    permission_classes = [IsSuperAdmin]

    def get(self, request):
        settings_obj, _ = SiteSettings.objects.get_or_create(pk=1)
        serializer = SiteSettingsSerializer(settings_obj, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        settings_obj, _ = SiteSettings.objects.get_or_create(pk=1)
        serializer = SiteSettingsSerializer(settings_obj, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
