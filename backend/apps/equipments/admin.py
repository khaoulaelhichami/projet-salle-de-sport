from django.contrib import admin
from .models import Equipment, MaintenanceRecord


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'condition', 'maintenance_date', 'next_maintenance')
    list_filter = ('condition',)
    search_fields = ('name', 'serial_number')


@admin.register(MaintenanceRecord)
class MaintenanceRecordAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'date', 'cost', 'technician')
