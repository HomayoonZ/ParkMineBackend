from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FuelConsumptionViewSet, DailyReportViewSet

router = DefaultRouter()
router.register(r'fuel-consumption', FuelConsumptionViewSet)
router.register(r'daily-reports', DailyReportViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
