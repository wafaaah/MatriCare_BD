from django.contrib import admin
from django.contrib.admin.models import LogEntry

from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (
            "MatriCare details",
            {
                "fields": (
                    "role",
                    "phone",
                    "preferred_language",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "MatriCare details",
            {
                "classes": ("wide",),
                "fields": (
                    "first_name",
                    "last_name",
                    "email",
                    "role",
                    "phone",
                    "preferred_language",
                ),
            },
        ),
    )

    list_display = (
        "username",
        "get_full_name",
        "email",
        "role",
        "is_active",
        "is_staff",
        "last_login",
        "date_joined",
    )

    list_filter = (
        "role",
        "is_active",
        "is_staff",
        "date_joined",
        "last_login",
    )

    search_fields = (
        "username",
        "first_name",
        "last_name",
        "email",
        "phone",
    )

    ordering = ("-date_joined",)
    date_hierarchy = "date_joined"


@admin.register(LogEntry)
class AdminActivityLog(admin.ModelAdmin):
    list_display = (
        "action_time",
        "user",
        "content_type",
        "object_repr",
        "action_flag",
        "change_message",
    )

    list_filter = ("action_flag", "content_type", "action_time")
    search_fields = ("user__username", "object_repr", "change_message")
    ordering = ("-action_time",)
    date_hierarchy = "action_time"

    readonly_fields = (
        "action_time",
        "user",
        "content_type",
        "object_id",
        "object_repr",
        "action_flag",
        "change_message",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_view_permission(self, request, obj=None):
        return request.user.is_active and request.user.is_staff