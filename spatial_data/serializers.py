from rest_framework import serializers
from .models import DEMData, SpatialLayer

class DEMDataSerializer(serializers.ModelSerializer):
    mine_name = serializers.CharField(source='mine.name', read_only=True)
    file_size = serializers.SerializerMethodField()
    
    class Meta:
        model = DEMData
        fields = ['id', 'mine', 'mine_name', 'survey_date', 'dem_file', 
                  'resolution', 'min_elevation', 'max_elevation', 
                  'notes', 'uploaded_at', 'file_size']
        read_only_fields = ['id', 'uploaded_at']
    
    def get_file_size(self, obj):
        """حجم فایل به MB"""
        if obj.dem_file:
            return round(obj.dem_file.size / (1024 * 1024), 2)
        return None
    
    def validate_dem_file(self, value):
        """اعتبارسنجی فایل DEM"""
        # محدودیت حجم: 100 MB
        if value.size > 100 * 1024 * 1024:
            raise serializers.ValidationError('حجم فایل نباید بیشتر از 100 مگابایت باشد')
        
        # فرمت‌های مجاز
        allowed_extensions = ['.tif', '.tiff', '.asc', '.dem']
        if not any(value.name.lower().endswith(ext) for ext in allowed_extensions):
            raise serializers.ValidationError(f'فرمت فایل باید یکی از موارد زیر باشد: {", ".join(allowed_extensions)}')
        
        return value

class SpatialLayerSerializer(serializers.ModelSerializer):
    mine_name = serializers.CharField(source='mine.name', read_only=True)
    file_size = serializers.SerializerMethodField()
    
    class Meta:
        model = SpatialLayer
        fields = ['id', 'mine', 'mine_name', 'name', 'layer_type', 
                  'geojson_file', 'properties_schema', 'uploaded_at', 'file_size']
        read_only_fields = ['id', 'uploaded_at']
    
    def get_file_size(self, obj):
        if obj.geojson_file:
            return round(obj.geojson_file.size / (1024 * 1024), 2)
        return None
    
    def validate_geojson_file(self, value):
        """اعتبارسنجی فایل GeoJSON"""
        # محدودیت حجم: 50 MB
        if value.size > 50 * 1024 * 1024:
            raise serializers.ValidationError('حجم فایل نباید بیشتر از 50 مگابایت باشد')
        
        # فرمت‌های مجاز
        allowed_extensions = ['.geojson', '.json', '.kml']
        if not any(value.name.lower().endswith(ext) for ext in allowed_extensions):
            raise serializers.ValidationError(f'فرمت فایل باید یکی از موارد زیر باشد: {", ".join(allowed_extensions)}')
        
        return value
