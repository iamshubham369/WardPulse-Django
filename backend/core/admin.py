from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Ward

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Profile Details', {'fields': ('role', 'phone', 'ward', 'karma', 'level', 'kyc_number', 'kyc_type', 'is_verified')}),
    )
    list_display = ('username', 'email', 'role', 'ward', 'karma', 'is_verified', 'is_staff')
    list_filter = ('role', 'is_verified', 'is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('username', 'email', 'phone')
    ordering = ('username',)

@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ('name', 'number', 'center_lat', 'center_lng')
    search_fields = ('name', 'number')
    ordering = ('number',)
