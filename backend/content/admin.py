from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import PageContents, CompanyInfo, SiteSettings, SocialLink


class SingletonModelAdmin(admin.ModelAdmin):
    """Singleton admin — auto-creates the object if missing, auto-redirects to edit."""

    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        """Auto-redirect to the single object's edit page, creating it if needed."""
        obj = self.model.objects.first()
        if not obj:
            obj = self.model.objects.create()
        app = self.model._meta.app_label
        model = self.model._meta.model_name
        url = reverse(f'admin:{app}_{model}_change', args=[obj.pk])
        return redirect(url)


@admin.register(PageContents)
class PageContentsAdmin(SingletonModelAdmin):
    list_display = ('__str__', 'updated_at')
    save_on_top = True

    fieldsets = (
        ('🏠 Home Page — Hero Section', {
            'fields': ('home_hero_title', 'home_hero_body', 'home_hero_image'),
            'description': 'Main banner visible on the homepage.',
        }),
        ('🏠 Home Page — About Section', {
            'fields': ('home_about_title', 'home_about_body'),
        }),
        ('🏠 Home Page — Call to Action', {
            'fields': ('home_cta_title', 'home_cta_body'),
        }),
        ('📄 About Page — Hero', {
            'fields': ('about_hero_title', 'about_hero_body', 'about_hero_image'),
            'classes': ('collapse',),
        }),
        ('📄 About Page — Who We Are', {
            'fields': ('about_who_we_are_title', 'about_who_we_are_body', 'about_who_we_are_image'),
            'classes': ('collapse',),
        }),
        ('📄 About Page — Mission & Vision', {
            'fields': ('about_mission_title', 'about_mission_body', 'about_vision_title', 'about_vision_body'),
            'classes': ('collapse',),
        }),
        ('📄 About Page — Conclusion CTA', {
            'fields': ('about_conclusion_title', 'about_conclusion_body'),
            'classes': ('collapse',),
        }),
    )


@admin.register(CompanyInfo)
class CompanyInfoAdmin(SingletonModelAdmin):
    list_display = ('name', 'phone', 'email', 'updated_at')
    save_on_top = True

    fieldsets = (
        ('Company Details', {
            'fields': ('name', 'phone', 'email', 'address'),
            'description': 'This information appears across the website (header, footer, contact page).',
        }),
    )


class SocialLinkInline(admin.TabularInline):
    model = SocialLink
    extra = 1
    fields = ('platform', 'url')
    verbose_name = "Social Media Link"
    verbose_name_plural = "Social Media Links"


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonModelAdmin):
    list_display = ('site_name', 'logo_preview', 'updated_at')
    save_on_top = True
    inlines = [SocialLinkInline]

    fieldsets = (
        ('Branding', {
            'fields': ('site_name', 'logo', 'logo_preview_large', 'favicon', 'footer_description'),
            'description': 'Logo, favicon, and short text descriptions used across the site.',
        }),
        ('SEO', {
            'fields': ('meta_description',),
        }),
    )
    readonly_fields = ('logo_preview_large',)

    def logo_preview(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" height="40" style="border-radius:4px;" />', obj.logo.url
            )
        return "—"
    logo_preview.short_description = 'Logo'

    def logo_preview_large(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" style="max-height:120px; border-radius:8px; '
                'border:2px solid #444;" />', obj.logo.url
            )
        return mark_safe('<span style="color:#888;">No logo uploaded</span>')
    logo_preview_large.short_description = 'Current Logo'
