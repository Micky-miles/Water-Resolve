from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import YourCustomUser, WaterIssueReport


# -----------------------------
# Remove LoginSession completely
# -----------------------------

@admin.register(WaterIssueReport)
class WaterIssueReportAdmin(admin.ModelAdmin):
    list_display = (
        'first_name', 'last_name', 'phone', 'email',
        'issue_type', 'priority', 'technician', 'status', 'submitted_at'
    )
    search_fields = ('first_name', 'last_name', 'phone', 'email', 'issue_type')
    list_filter = ('issue_type', 'priority', 'status', 'submitted_at')
    ordering = ('-submitted_at',)

    # THIS MAKES THE TECHNICIAN FIELD EDITABLE IN admin
    fields = (
        'first_name', 'last_name', 'phone', 'email', 'location',
        'issue_type', 'priority', 'description', 'photo',
        'technician',  # <-- Add this
        'status'
    )



@admin.register(YourCustomUser)
class CustomUserAdmin(UserAdmin):
    model = YourCustomUser

    fieldsets = UserAdmin.fieldsets + (
        ("Additional Info", {"fields": ("phone", "location")}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Additional Info", {"fields": ("phone", "location")}),
    )
