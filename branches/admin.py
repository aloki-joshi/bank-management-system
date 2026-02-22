from django.contrib import admin
from .models import Branch, ManagerMessage
from .models import Branch

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'city')
    search_fields = ('name', 'city')
    list_filter = ('city',)




# --- Manager Message Admin ---
@admin.register(ManagerMessage)
class ManagerMessageAdmin(admin.ModelAdmin):

    # Same simple list style
    list_display = (
        "customer",
        "manager",
        "branch",
        "message",
        "reply",
        "created_at",
    )

    # Fields visible in detail page
    fields = (
        "customer",
        "manager",
        "branch",
        "message",
        "reply",
    )

    # Prevent modifying original message fields
    readonly_fields = (
        "customer",
        "manager",
        "branch",
        "message",
        "created_at",
    )
