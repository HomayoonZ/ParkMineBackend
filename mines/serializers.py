from rest_framework import serializers
from .models import Mine, MineOrthophoto

class MineSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)
    
    class Meta:
        model = Mine
        fields = [
            'id', 'name', 'mine_type', 'status',
            'latitude', 'longitude', 'area_hectares',
            'boundary_geojson', 'boundary_file',
            'geoserver_boundary_layer', 'geoserver_orthophoto_layer',
            'owner', 'owner_name', 'owner_company',
            'description', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'owner', 
                            'geoserver_boundary_layer', 'geoserver_orthophoto_layer']
        extra_kwargs = {
            'latitude': {'required': False, 'allow_null': True},
            'longitude': {'required': False, 'allow_null': True},
            'area_hectares': {'required': False, 'allow_null': True},
            'boundary_geojson': {'required': False, 'allow_null': True},
            'boundary_file': {'required': False, 'allow_null': True},
            'owner_company': {'required': False, 'allow_blank': True},
            'description': {'required': False, 'allow_blank': True},
        }


class MineOrthophotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MineOrthophoto
        fields = [
            'id', 'mine', 'name', 'capture_date', 'resolution',
            'file', 'file_format', 'geoserver_layer', 'published',
            'file_size_mb', 'bounds', 'created_at'
        ]
        read_only_fields = ['id', 'geoserver_layer', 'published', 'file_size_mb', 'bounds', 'created_at']


class MineListSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)
    has_boundary = serializers.SerializerMethodField()
    orthophoto_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Mine
        fields = ['id', 'name', 'mine_type', 'status', 'owner_name', 'owner_company',
                  'has_boundary', 'orthophoto_count', 'created_at']
    
    def get_has_boundary(self, obj):
        return bool(obj.boundary_geojson or obj.boundary_file)
    
    def get_orthophoto_count(self, obj):
        return obj.orthophotos.count()
