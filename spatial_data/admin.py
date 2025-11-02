from django.contrib import admin
from .models import DEMData, SpatialLayer

@admin.register(DEMData)
class DEMDataAdmin(admin.ModelAdmin):
    list_display = ['mine', 'survey_date', 'resolution', 'uploaded_at']
    list_filter = ['survey_date']
    
@admin.register(SpatialLayer)
class SpatialLayerAdmin(admin.ModelAdmin):
    list_display = ['name', 'layer_type', 'mine', 'uploaded_at']
    list_filter = ['layer_type']
