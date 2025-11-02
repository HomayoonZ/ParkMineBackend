from rest_framework import serializers
from .models import FuelConsumption, DailyReport


class FuelConsumptionSerializer(serializers.ModelSerializer):
    mine_name = serializers.CharField(source='mine.name', read_only=True)
    
    class Meta:
        model = FuelConsumption
        fields = ['id', 'mine', 'mine_name', 'date', 'fuel_amount', 
                  'fuel_type', 'vehicle_count', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']


class DailyReportSerializer(serializers.ModelSerializer):
    mine_name = serializers.CharField(source='mine.name', read_only=True)
    
    class Meta:
        model = DailyReport
        fields = ['id', 'mine', 'mine_name', 'date', 
                  'ore_extracted', 'waste_removed', 'working_hours',
                  'equipment_downtime', 'incidents', 'notes', 'created_at']
        read_only_fields = ['id', 'created_at']
