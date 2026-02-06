from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import UserChangeForm

from core.models import (
    PhoneNumber,
    Address,
    User
)


@admin.register(PhoneNumber)
class PhoneAdmin(admin.ModelAdmin):
    def has_module_permission(self, request):
        return False


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):

    def has_module_permission(self, request):
        return False


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    ordering = ('uid',)
    readonly_fields = ('last_login', 'date_joined', 'uid')
    list_display = [
        'uid',
        'first_name',
        'last_name',
        'gender',
        'phone',
        'email',
        'kyc_status',
        'date_joined',
    ]
    list_display_links = [
        'uid',
        'first_name',
        'last_name'
    ]
    search_fields = list_display
    list_filter = [
        'is_active',
        'is_staff',
        'is_superuser',
        'marital_status',
        'kyc_status'
    ]
    filter_horizontal = [
        'groups',
        'user_permissions'
    ]

    fieldsets = (
        (None, {'fields': ('uid', 'password')}),

        ('Personal Details', {
            'fields': (
                'photo',
                'first_name',
                'middle_name',
                'last_name',
                'date_of_birth',
                'gender',
                'marital_status',
                'nationality',
            )
        }),

        ('Contact Details', {
            'fields': (
                'email',
                'phone',
                'alternative_phone',
            )
        }),

        ('Address Details', {
            'fields': (
                'premanent_address',
                'temporary_address',
            )
        }),

        ('KYC Details', {
            'fields': (
                'aadhar_number',
                'pan_number',
                'signature',
                'kyc_status',
            )
        }),

        ('Permissions', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),

        ('Important Dates', {
            'fields': (
                'last_login',
                'date_joined',
            )
        }),
    )


    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                # Personal
                'photo',
                'first_name',
                'middle_name',
                'last_name',
                'date_of_birth',
                'gender',
                'marital_status',
                'nationality',

                # Contact
                'email',
                'phone',
                'alternative_phone',

                # Address
                'premanent_address',
                'temporary_address',

                # KYC
                'aadhar_number',
                'pan_number',
                'signature',
                'kyc_status',

                # System
                'is_staff',
                'is_superuser',
                'is_active',
            ),
        }),
    )


    def get_form(self, request, obj=None, **kwargs):
        defaults = {}
        if obj is None:
            defaults["form"] = self.add_form
        defaults.update(kwargs)
        return super().get_form(request, obj, **defaults)
