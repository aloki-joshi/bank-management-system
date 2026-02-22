from django.contrib import admin
from .models import Profile, Account


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'branch', 'balance', 'account_number')
    readonly_fields = ('account_number',)

    def account_number(self, obj):
        account = Account.objects.filter(user=obj.user).first()
        if account:
            return account.account_number
        return "-"

    account_number.short_description = "Account Number"


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'branch',
        'account_number',
        'balance',
        'created_at',
        'is_active',
    )

    search_fields = ('user__username', 'account_number')
    list_filter = ('created_at', 'is_active', 'branch')
