from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import User


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'role')


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = '__all__'


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    model = User

    list_display = (
        'email', 'full_name_display', 'role_badge',
        'status_badge', 'last_login', 'created_at',
    )
    list_display_links = ('email',)
    list_filter = ('role', 'is_active', 'is_staff', 'is_superuser')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('-created_at',)
    list_per_page = 25
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at', 'last_login')

    fieldsets = (
        ('Login Credentials', {
            'fields': ('email', 'password'),
        }),
        ('Personal Information', {
            'fields': ('first_name', 'last_name'),
        }),
        ('Role & Permissions', {
            'fields': ('role', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        ('Timestamps', {
            'fields': ('last_login', 'created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    add_fieldsets = (
        ('Create New User', {
            'classes': ('wide',),
            'fields': (
                'email', 'first_name', 'last_name', 'role',
                'password1', 'password2', 'is_active', 'is_staff',
            ),
        }),
    )

    @admin.display(description='Full Name')
    def full_name_display(self, obj):
        name = f'{obj.first_name} {obj.last_name}'.strip()
        return name if name else '—'

    @admin.display(description='Role')
    def role_badge(self, obj):
        styles = {
            'super_admin': ('#e53935', '🛡️ Super Admin'),
            'admin': ('#1e88e5', '👤 Admin'),
        }
        color, label = styles.get(obj.role, ('#757575', obj.role))
        return format_html(
            '<span style="background:{}; color:#fff; padding:3px 10px; '
            'border-radius:12px; font-size:11px; font-weight:600;">{}</span>',
            color, label
        )

    @admin.display(description='Status')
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

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            qs = qs.filter(is_superuser=False)
        return qs

    def get_readonly_fields(self, request, obj=None):
        readonly = list(self.readonly_fields)
        if not request.user.is_superuser:
            readonly += ['is_superuser', 'is_staff', 'user_permissions', 'groups']
        return readonly

    def has_delete_permission(self, request, obj=None):
        if not request.user.is_superuser:
            return False
        if obj and obj.pk == request.user.pk:
            return False
        return True

    def save_model(self, request, obj, form, change):
        if not request.user.is_superuser and obj.role == 'super_admin':
            obj.role = 'admin'
        super().save_model(request, obj, form, change)

    actions = ['activate_users', 'deactivate_users']

    @admin.action(description='✅ Activate selected users')
    def activate_users(self, request, queryset):
        count = queryset.update(is_active=True)
        self.message_user(request, f'✅ {count} user(s) activated.')

    @admin.action(description='🚫 Deactivate selected users')
    def deactivate_users(self, request, queryset):
        count = queryset.exclude(pk=request.user.pk).update(is_active=False)
        self.message_user(request, f'🚫 {count} user(s) deactivated.')
