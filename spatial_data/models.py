from django.db import models
from mines.models import Mine
import uuid

class DEMData(models.Model):
    """مدل DEM"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    mine = models.ForeignKey(Mine, on_delete=models.CASCADE, related_name='dem_data')
    
    survey_date = models.DateField(verbose_name='تاریخ برداشت')
    dem_file = models.FileField(upload_to='dems/', verbose_name='فایل DEM')
    
    resolution = models.DecimalField(max_digits=5, decimal_places=2, help_text='متر', verbose_name='وضوح مکانی')
    min_elevation = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    max_elevation = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    
    notes = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'DEM'
        verbose_name_plural = 'DEMها'
        ordering = ['-survey_date']
    
    def __str__(self):
        return f"DEM {self.mine.name} - {self.survey_date}"

class SpatialLayer(models.Model):
    """لایه‌های مکانی (شیپ فایل، GeoJSON)"""
    LAYER_TYPE_CHOICES = [
        ('geology', 'زمین‌شناسی'),
        ('fault', 'گسل'),
        ('geophysics', 'ژئوفیزیک'),
        ('geochemistry', 'ژئوشیمی'),
        ('boundary', 'محدوده معدن'),
        ('other', 'سایر'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    mine = models.ForeignKey(Mine, on_delete=models.CASCADE, related_name='spatial_layers')
    
    name = models.CharField(max_length=200, verbose_name='نام لایه')
    layer_type = models.CharField(max_length=20, choices=LAYER_TYPE_CHOICES, verbose_name='نوع لایه')
    
    geojson_file = models.FileField(upload_to='spatial_layers/', verbose_name='فایل GeoJSON')
    properties_schema = models.JSONField(blank=True, null=True, help_text='Schema of properties')
    
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'لایه مکانی'
        verbose_name_plural = 'لایه‌های مکانی'
    
    def __str__(self):
        return f"{self.name} ({self.mine.name})"
