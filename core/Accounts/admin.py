from django.contrib import admin
from .models import User, Profile
from django.contrib.auth.admin import UserAdmin
from django.utils.timezone import localtime
from django.utils.html import format_html
from .forms import CustomUserCreationForm

# Register your models here.

class ProfileInline(admin.StackedInline):
    model= Profile
    extra= 0

class CustomUserAdmin(UserAdmin):
    model= User
    inlines= (ProfileInline,)

    def formatted_date_joined(self, obj):
        return localtime(obj.date_joined).strftime('%Y-%m-%d %H:%M')
    formatted_date_joined.short_description= "Date Joined"

    list_display= (
       'email', 'is_superuser', 'is_active', 'formatted_date_joined' 
    )
    list_filter = (
        'email', 'is_superuser', 'is_active'
        )
    search_fields = ('email',)
    ordering = ('email',)
    fieldsets = (
        ('AUTHENTICATION', {
            "fields": (
                'email', 'password'
            )
        }),
        ('PERMISSIONS', {
            "fields": (
                'is_staff', 'is_active', 'is_superuser'
            )
        }),
        ('GROUP PERMISSIONS', {
            "fields": (
                'groups', 'user_permissions'
            )
        }),
        ('IMPORTANT DATES', {
            "fields": ('last_login',)
        })
    )
    add_fieldsets = (
        (None, {
            "classes": ('wide',),
            "fields": (
                'email', 'password1', 'password2', 'is_staff', 'is_active', 'is_superuser'
                )
        }),
    )
    add_form = CustomUserCreationForm

class CustomProfileAdmin(admin.ModelAdmin):
    model = Profile

    def formatted_date_joined(self, obj):
        return localtime(obj.date_joined).strftime("%Y-%m-%d %H:%M")
    formatted_date_joined.short_description = "Date Joined"

    list_display = (
        'user', 'first_name', 'last_name', 'profile_image_preview', 'formatted_date_joined'
        )
    list_filter = (
        'user', 'date_joined'
        )
    search_fields = ('user__email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    readonly_fields = (
        'formatted_date_joined', 'updated_date'
        )
    fieldsets = (
        ('USER INFO', {
            "fields": ('user',)
        }),
        ('PERSONAL INFO', {
            "fields": (
                'first_name', 'last_name', 'image', 'description'
            )
        }),
        ('TIMESTAMPS', {
            "fields": (
                'formatted_date_joined', 'updated_date'
            )
        }),
    )

    def profile_image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:50%;" />',
                obj.image.url
            )
        return "-"
    profile_image_preview.short_description = "Image"

admin.site.register(User, CustomUserAdmin)
admin.site.register(Profile, CustomProfileAdmin)