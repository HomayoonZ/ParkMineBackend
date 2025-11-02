from django.contrib import admin
from .models import FuelConsumption, DailyReport


@admin.register(FuelConsumption)
class FuelConsumptionAdmin(admin.ModelAdmin):
    list_display = ['mine', 'date', 'fuel_type', 'fuel_amount', 'vehicle_count']
    list_filter = ['fuel_type', 'mine', 'date']
    search_fields = ['mine__name', 'notes']
    date_hierarchy = 'date'
    ordering = ['-date']


@admin.register(DailyReport)
class DailyReportAdmin(admin.ModelAdmin):
    list_display = ['mine', 'date', 'ore_extracted', 'waste_removed', 'working_hours', 'incidents']
    list_filter = ['mine', 'date']
    search_fields = ['mine__name', 'notes']
    date_hierarchy = 'date'
    ordering = ['-date']
