from django.contrib import admin
from .models import GymClass, ClassReservation


@admin.register(GymClass)
class GymClassAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'coach', 'date', 'start_time', 'end_time', 'capacity', 'is_active')
    list_filter = ('category', 'is_active', 'date')
    search_fields = ('title', 'coach__email')


@admin.register(ClassReservation)
class ClassReservationAdmin(admin.ModelAdmin):
    list_display = ('member', 'gym_class', 'status', 'reservation_date')
    list_filter = ('status',)
