from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import date, timedelta
from .models import FuelConsumption, DailyReport
from .serializers import FuelConsumptionSerializer, DailyReportSerializer


class FuelConsumptionViewSet(viewsets.ModelViewSet):
    queryset = FuelConsumption.objects.all()
    serializer_class = FuelConsumptionSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = FuelConsumption.objects.all()
        mine_id = self.request.query_params.get('mine', None)
        start_date = self.request.query_params.get('start_date', None)
        end_date = self.request.query_params.get('end_date', None)
        
        if mine_id:
            queryset = queryset.filter(mine_id=mine_id)
        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        if end_date:
            queryset = queryset.filter(date__lte=end_date)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def today(self, request):
        """داده‌های امروز"""
        mine_id = request.query_params.get('mine')
        if not mine_id:
            return Response({'error': 'mine parameter required'}, status=400)
        
        today = date.today()
        data = FuelConsumption.objects.filter(mine_id=mine_id, date=today).first()
        
        if data:
            serializer = self.get_serializer(data)
            return Response(serializer.data)
        return Response({'message': 'No data for today'}, status=404)


class DailyReportViewSet(viewsets.ModelViewSet):
    queryset = DailyReport.objects.all()
    serializer_class = DailyReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = DailyReport.objects.all()
        mine_id = self.request.query_params.get('mine', None)
        start_date = self.request.query_params.get('start_date', None)
        end_date = self.request.query_params.get('end_date', None)
        
        if mine_id:
            queryset = queryset.filter(mine_id=mine_id)
        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        if end_date:
            queryset = queryset.filter(date__lte=end_date)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def today(self, request):
        """گزارش امروز"""
        mine_id = request.query_params.get('mine')
        if not mine_id:
            return Response({'error': 'mine parameter required'}, status=400)
        
        today = date.today()
        data = DailyReport.objects.filter(mine_id=mine_id, date=today).first()
        
        if data:
            serializer = self.get_serializer(data)
            return Response(serializer.data)
        return Response({'message': 'No report for today'}, status=404)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """آمار کلی"""
        mine_id = request.query_params.get('mine')
        if not mine_id:
            return Response({'error': 'mine parameter required'}, status=400)
        
        # 30 روز اخیر
        thirty_days_ago = date.today() - timedelta(days=30)
        reports = DailyReport.objects.filter(
            mine_id=mine_id,
            date__gte=thirty_days_ago
        )
        
        from django.db.models import Sum, Avg
        stats = reports.aggregate(
            total_ore=Sum('ore_extracted'),
            total_waste=Sum('waste_removed'),
            avg_working_hours=Avg('working_hours'),
            total_incidents=Sum('incidents')
        )
        
        return Response(stats)
