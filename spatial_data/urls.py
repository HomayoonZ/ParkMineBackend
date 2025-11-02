from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DEMDataViewSet, SpatialLayerViewSet

router = DefaultRouter()
router.register(r'dems', DEMDataViewSet, basename='dem')
router.register(r'layers', SpatialLayerViewSet, basename='layer')

urlpatterns = [
    path('', include(router.urls)),
]
