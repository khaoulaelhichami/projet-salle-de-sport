from django.contrib import admin
from .models import Membership


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ('member', 'membership_type', 'start_date', 'end_date', 'price', 'status')
    list_filter = ('membership_type', 'status')
    search_fields = ('member__email', 'member__username')
    ordering = ('-created_at',)
