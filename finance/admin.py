from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, FinancialRecord


admin.site.register(User, UserAdmin)


# customizied admin
@admin.register(FinancialRecord)
class FinancialRecordAdmin(admin.ModelAdmin):
    list_display = ('user', 'transaction_type', 'amount', 'category', 'date')#shows columns like table
    list_filter = ('transaction_type', 'category', 'date')#adds filter on the side
    search_fields = ('user__username', 'category', 'notes') #for searchbox