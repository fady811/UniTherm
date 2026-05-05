from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.db import models as django_models
from django.db.models import Count
from .models import Category, Product, ProductImage
from .widgets import JSONListWidget


# ──────────────────────────────────────────────────────────────
# Inline: Product Gallery Images
# ──────────────────────────────────────────────────────────────

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    max_num = 10
    fields = ('image', 'image_preview', 'alt_text', 'sort_order')
    readonly_fields = ('image_preview',)
    ordering = ('sort_order',)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:60px; width:60px; object-fit:cover; '
                'border-radius:6px; border:2px solid #333;" />',
                obj.image.url
            )
        return mark_safe(
            '<span style="color:#888; font-style:italic;">No image</span>'
        )
    image_preview.short_description = 'Preview'


# ──────────────────────────────────────────────────────────────
# Category Admin
# ──────────────────────────────────────────────────────────────

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'product_count', 'sort_order', 'status_badge')
    list_display_links = ('name',)
    list_editable = ('sort_order',)
    list_filter = ('is_active',)
    search_fields = ('name', 'slug', 'description')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('sort_order', 'name')
    list_per_page = 25

    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'description'),
        }),
        ('Display Settings', {
            'fields': ('sort_order', 'is_active'),
            'classes': ('wide',),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _product_count=Count('products')
        )

    @admin.display(description='Products', ordering='_product_count')
    def product_count(self, obj):
        count = obj._product_count
        color = '#28a745' if count > 0 else '#6c757d'
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 10px; '
            'border-radius:12px; font-size:12px; font-weight:600;">{}</span>',
            color, count
        )

    @admin.display(description='Status', boolean=False)
    def status_badge(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="background:{}; color:#fff; padding:3px 10px; '
                'border-radius:12px; font-size:11px; font-weight:600;">{}</span>',
                '#28a745', '● Active'
            )
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 10px; '
            'border-radius:12px; font-size:11px; font-weight:600;">{}</span>',
            '#dc3545', '● Inactive'
        )


# ──────────────────────────────────────────────────────────────
# Product Admin
# ──────────────────────────────────────────────────────────────

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'image_thumb', 'title', 'category', 'featured_badge',
        'status_badge', 'sort_order', 'updated_at',
    )
    list_display_links = ('title',)
    list_editable = ('sort_order',)
    list_filter = ('is_active', 'is_featured', 'category', 'created_at')
    search_fields = ('title', 'slug', 'short_description', 'full_description')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    ordering = ('sort_order', '-created_at')
    list_per_page = 20
    list_select_related = ('category',)
    autocomplete_fields = ('category',)
    save_on_top = True
    inlines = [ProductImageInline]

    # Apply the custom dynamic list widget to all JSONFields
    formfield_overrides = {
        django_models.JSONField: {'widget': JSONListWidget},
    }

    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'main_image', 'image_full_preview'),
            'description': 'Core product identity — title, URL slug, and primary image.',
        }),
        ('Descriptions', {
            'fields': ('short_description', 'full_description'),
            'description': 'Short description appears in cards; full description on the product page.',
        }),
        ('Specifications & Lists', {
            'fields': ('features', 'applications', 'benefits'),
            'description': mark_safe(
                '<div style="color: #4fc3f7; margin-bottom: 15px; font-weight: 600;">'
                '<i class="fas fa-info-circle mr-1"></i> Add multiple items below. '
                'They will be saved as a clean list automatically.</div>'
            ),
        }),
        ('Visibility & Sorting', {
            'fields': ('is_featured', 'is_active', 'sort_order'),
        }),
    )
    readonly_fields = ('image_full_preview',)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category')

    @admin.display(description='Image')
    def image_thumb(self, obj):
        if obj.main_image:
            return format_html(
                '<img src="{}" style="height:45px; width:45px; object-fit:cover; '
                'border-radius:8px; border:2px solid #444;" />',
                obj.main_image.url
            )
        return mark_safe(
            '<span style="display:inline-block; width:45px; height:45px; '
            'background:#2d2d2d; border-radius:8px; text-align:center; '
            'line-height:45px; color:#888; font-size:18px;">📦</span>'
        )

    @admin.display(description='Preview')
    def image_full_preview(self, obj):
        if obj.main_image:
            return format_html(
                '<img src="{}" style="max-height:200px; border-radius:8px; '
                'border:2px solid #444;" />',
                obj.main_image.url
            )
        return mark_safe(
            '<span style="color:#888; font-style:italic;">No image uploaded</span>'
        )

    @admin.display(description='Featured')
    def featured_badge(self, obj):
        if obj.is_featured:
            return mark_safe(
                '<span style="background:linear-gradient(135deg, #f093fb, #f5576c); '
                'color:#fff; padding:3px 10px; border-radius:12px; '
                'font-size:11px; font-weight:600;">⭐ Featured</span>'
            )
        return mark_safe(
            '<span style="color:#666; font-size:11px;">—</span>'
        )

    @admin.display(description='Status')
    def status_badge(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="background:{}; color:#fff; padding:3px 10px; '
                'border-radius:12px; font-size:11px; font-weight:600;">'
                '{}</span>',
                '#28a745', '● Active'
            )
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 10px; '
            'border-radius:12px; font-size:11px; font-weight:600;">'
            '{}</span>',
            '#dc3545', '● Inactive'
        )

    actions = [
        'activate_products',
        'deactivate_products',
        'mark_as_featured',
        'unmark_featured',
    ]

    @admin.action(description='✅ Activate selected products')
    def activate_products(self, request, queryset):
        count = queryset.update(is_active=True)
        self.message_user(request, f'✅ {count} product(s) activated successfully.')

    @admin.action(description='🚫 Deactivate selected products')
    def deactivate_products(self, request, queryset):
        count = queryset.update(is_active=False)
        self.message_user(request, f'🚫 {count} product(s) deactivated.')

    @admin.action(description='⭐ Mark as featured')
    def mark_as_featured(self, request, queryset):
        count = queryset.update(is_featured=True)
        self.message_user(request, f'⭐ {count} product(s) marked as featured.')

    @admin.action(description='Remove featured status')
    def unmark_featured(self, request, queryset):
        count = queryset.update(is_featured=False)
        self.message_user(request, f'{count} product(s) removed from featured.')


# ──────────────────────────────────────────────────────────────
# ProductImage Admin (standalone, for managing gallery)
# ──────────────────────────────────────────────────────────────

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'product', 'alt_text', 'sort_order')
    list_display_links = ('product',)
    list_editable = ('sort_order',)
    list_filter = ('product__category',)
    search_fields = ('alt_text', 'product__title')
    list_select_related = ('product',)
    list_per_page = 30
    autocomplete_fields = ('product',)

    @admin.display(description='Preview')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px; width:50px; object-fit:cover; '
                'border-radius:6px; border:2px solid #444;" />',
                obj.image.url
            )
        return mark_safe('<span style="color:#888;">—</span>')
