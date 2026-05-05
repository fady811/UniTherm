from rest_framework import serializers
from .models import PageContents, CompanyInfo, SiteSettings


def build_absolute_url(request, path):
    if not path:
        return None
    if request:
        return request.build_absolute_uri(path)
    return path


class PageContentsSerializer(serializers.ModelSerializer):
    home_hero_image = serializers.SerializerMethodField()
    about_hero_image = serializers.SerializerMethodField()
    about_who_we_are_image = serializers.SerializerMethodField()

    class Meta:
        model = PageContents
        fields = '__all__'

    def get_home_hero_image(self, obj):
        request = self.context.get('request')
        if obj.home_hero_image:
            return build_absolute_url(request, obj.home_hero_image.url)
        return None

    def get_about_hero_image(self, obj):
        request = self.context.get('request')
        if obj.about_hero_image:
            return build_absolute_url(request, obj.about_hero_image.url)
        return None

    def get_about_who_we_are_image(self, obj):
        request = self.context.get('request')
        if obj.about_who_we_are_image:
            return build_absolute_url(request, obj.about_who_we_are_image.url)
        return None


class CompanyInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyInfo
        fields = '__all__'


class SiteSettingsSerializer(serializers.ModelSerializer):
    logo = serializers.SerializerMethodField()
    favicon = serializers.SerializerMethodField()
    social_links = serializers.SerializerMethodField()

    class Meta:
        model = SiteSettings
        fields = '__all__'

    def get_social_links(self, obj):
        links = obj.social_links_set.all()
        return {link.platform: link.url for link in links}

    def get_logo(self, obj):
        request = self.context.get('request')
        if obj.logo:
            return build_absolute_url(request, obj.logo.url)
        return None

    def get_favicon(self, obj):
        request = self.context.get('request')
        if obj.favicon:
            return build_absolute_url(request, obj.favicon.url)
        return None
