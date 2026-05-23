from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('member', 'amount', 'payment_method', 'payment_date', 'status')
    list_filter = ('status', 'payment_method')
    search_fields = ('member__email',)
    ordering = ('-created_at',)
