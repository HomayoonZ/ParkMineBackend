from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Mine
from .serializers import MineSerializer, MineListSerializer

class MineViewSet(viewsets.ModelViewSet):
    queryset = Mine.objects.all()
    serializer_class = MineSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return MineListSerializer
        return MineSerializer
    
    def perform_create(self, serializer):
        # ✅ owner رو از user فعلی بگیر
        print(f"Creating mine for user: {self.request.user}")  # برای دیباگ
        serializer.save(owner=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_mines(self, request):
        mines = self.queryset.filter(owner=request.user)
        serializer = self.get_serializer(mines, many=True)
        return Response(serializer.data)
