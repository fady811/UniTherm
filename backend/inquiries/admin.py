from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.utils import timezone
from .models import Inquiry


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = (
        'subject_truncated', 'full_name', 'company_display',
        'email_link', 'product_link', 'status_badge',
        'time_since_created', 'created_at',
    )
    list_display_links = ('subject_truncated',)
    list_filter = ('status', 'created_at', 'product__category')
    search_fields = (
        'full_name', 'email', 'phone', 'company',
        'subject', 'message',
    )
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    list_per_page = 25
    list_select_related = ('product',)
    autocomplete_fields = ('product',)
    save_on_top = True

    fieldsets = (
        ('Customer Information', {
            'fields': ('full_name', 'email', 'phone', 'company'),
            'description': 'Contact details submitted by the customer.',
        }),
        ('Inquiry Details', {
            'fields': ('subject', 'message', 'product'),
        }),
        ('Status & Internal Notes', {
            'fields': ('status', 'admin_notes'),
            'description': 'Update status and add internal notes visible only to staff.',
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('product')

    @admin.display(description='Subject')
    def subject_truncated(self, obj):
        text = obj.subject
        if len(text) > 50:
            text = text[:50] + '…'
        return text

    @admin.display(description='Company')
    def company_display(self, obj):
        if obj.company:
            return obj.company
        return mark_safe(
            '<span style="color:#666; font-style:italic; font-size:11px;">—</span>'
        )

    @admin.display(description='Email')
    def email_link(self, obj):
        return format_html(
            '<a href="mailto:{}" style="color:#4fc3f7; text-decoration:none;">{}</a>',
            obj.email, obj.email
        )

    @admin.display(description='Product')
    def product_link(self, obj):
        if obj.product:
            return format_html(
                '<span style="background:#37474f; color:#b0bec5; padding:2px 8px; '
                'border-radius:8px; font-size:11px;">{}</span>',
                obj.product.title[:30]
            )
        return mark_safe(
            '<span style="color:#666; font-size:11px;">General</span>'
        )

    @admin.display(description='Status')
    def status_badge(self, obj):
        STATUS_STYLES = {
            'new': ('#1976d2', '🔵 New'),
            'in_progress': ('#f57c00', '🟡 In Progress'),
            'responded': ('#388e3c', '🟢 Responded'),
            'closed': ('#616161', '⚫ Closed'),
        }
        bg, label = STATUS_STYLES.get(obj.status, ('#888', obj.status))
        return format_html(
            '<span style="background:{}; color:#fff; padding:4px 12px; '
            'border-radius:12px; font-size:11px; font-weight:600; '
            'white-space:nowrap;">{}</span>',
            bg, label
        )

    @admin.display(description='Age')
    def time_since_created(self, obj):
        delta = timezone.now() - obj.created_at
        days = delta.days
        if days == 0:
            hours = delta.seconds // 3600
            if hours == 0:
                mins = delta.seconds // 60
                label = f'{mins}m ago'
            else:
                label = f'{hours}h ago'
            color = '#4caf50'
        elif days <= 3:
            label = f'{days}d ago'
            color = '#ff9800'
        elif days <= 7:
            label = f'{days}d ago'
            color = '#f44336'
        else:
            label = f'{days}d ago'
            color = '#b71c1c'

        return format_html(
            '<span style="color:{}; font-weight:600; font-size:11px;">{}</span>',
            color, label
        )

    # ─── Bulk Actions ──────────────────────────────────────────
    actions = ['mark_in_progress', 'mark_responded', 'mark_closed', 'mark_new']

    @admin.action(description='🟡 Mark as In Progress')
    def mark_in_progress(self, request, queryset):
        count = queryset.update(status='in_progress')
        self.message_user(request, f'🟡 {count} inquiry(ies) marked as In Progress.')

    @admin.action(description='🟢 Mark as Responded')
    def mark_responded(self, request, queryset):
        count = queryset.update(status='responded')
        self.message_user(request, f'🟢 {count} inquiry(ies) marked as Responded.')

    @admin.action(description='⚫ Mark as Closed')
    def mark_closed(self, request, queryset):
        count = queryset.update(status='closed')
        self.message_user(request, f'⚫ {count} inquiry(ies) closed.')

    @admin.action(description='🔵 Reset to New')
    def mark_new(self, request, queryset):
        count = queryset.update(status='new')
        self.message_user(request, f'🔵 {count} inquiry(ies) reset to New.')
