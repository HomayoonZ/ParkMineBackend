from django.db import models
from mines.models import Mine


class FuelConsumption(models.Model):
    """مصرف سوخت معدن"""
    
    FUEL_TYPE_CHOICES = [
        ('diesel', 'دیزل'),
        ('gasoline', 'بنزین'),
        ('lpg', 'گاز مایع'),
    ]
    
    mine = models.ForeignKey(
        Mine, 
        on_delete=models.CASCADE, 
        related_name='fuel_consumptions',
        verbose_name='معدن'
    )
    date = models.DateField(verbose_name='تاریخ')
    fuel_amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name='مقدار سوخت (لیتر)'
    )
    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_TYPE_CHOICES,
        default='diesel',
        verbose_name='نوع سوخت'
    )
    vehicle_count = models.IntegerField(
        default=0,
        verbose_name='تعداد وسایل نقلیه'
    )
    notes = models.TextField(
        blank=True,
        verbose_name='یادداشت'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'مصرف سوخت'
        verbose_name_plural = 'مصرف سوخت'
        unique_together = ['mine', 'date']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.mine.name} - {self.date}"


class DailyReport(models.Model):
    """گزارش روزانه معدن"""
    
    mine = models.ForeignKey(
        Mine, 
        on_delete=models.CASCADE, 
        related_name='daily_reports',
        verbose_name='معدن'
    )
    date = models.DateField(verbose_name='تاریخ')
    ore_extracted = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name='ماده معدنی استخراج شده (تن)'
    )
    waste_removed = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name='باطله خارج شده (تن)'
    )
    working_hours = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name='ساعات کاری'
    )
    equipment_downtime = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name='زمان توقف تجهیزات (ساعت)'
    )
    incidents = models.IntegerField(
        default=0,
        verbose_name='تعداد حوادث'
    )
    notes = models.TextField(
        blank=True,
        verbose_name='یادداشت'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'گزارش روزانه'
        verbose_name_plural = 'گزارش‌های روزانه'
        unique_together = ['mine', 'date']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.mine.name} - {self.date}"
