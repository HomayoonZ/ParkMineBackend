from django.contrib import admin
from .models import Mine

@admin.register(Mine)
class MineAdmin(admin.ModelAdmin):
    list_display = ['name', 'mine_type', 'status', 'owner', 'created_at']
    list_filter = ['mine_type', 'status']
    search_fields = ['name', 'description']
    date_hierarchy = 'created_at'
