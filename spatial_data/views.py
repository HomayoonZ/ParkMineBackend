from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import DEMData, SpatialLayer
from .serializers import DEMDataSerializer, SpatialLayerSerializer

class DEMDataViewSet(viewsets.ModelViewSet):
    """ViewSet برای DEM"""
    queryset = DEMData.objects.all()
    serializer_class = DEMDataSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        mine_id = self.request.query_params.get('mine', None)
        if mine_id:
            queryset = queryset.filter(mine_id=mine_id)
        return queryset

class SpatialLayerViewSet(viewsets.ModelViewSet):
    """ViewSet برای لایه‌های مکانی"""
    queryset = SpatialLayer.objects.all()
    serializer_class = SpatialLayerSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        mine_id = self.request.query_params.get('mine', None)
        if mine_id:
            queryset = queryset.filter(mine_id=mine_id)
        return queryset
