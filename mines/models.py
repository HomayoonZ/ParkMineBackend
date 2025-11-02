from django.db import models
from django.contrib.auth import get_user_model
from django.conf import settings

User = get_user_model()


class Mine(models.Model):
    """مدل معدن"""
    
    # ✅ id رو اصلاً تعریف نکن - Django خودکار AutoField می‌سازه
    
    MINE_TYPE_CHOICES = [
        ('open_pit', 'روباز'),
        ('underground', 'زیرزمینی'),
        ('placer', 'رسوبی'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'فعال'),
        ('inactive', 'غیرفعال'),
        ('development', 'در حال توسعه'),
        ('closed', 'بسته شده'),
    ]
    
    # اطلاعات پایه
    name = models.CharField(max_length=255, verbose_name='نام معدن')
    mine_type = models.CharField(
        max_length=20, 
        choices=MINE_TYPE_CHOICES, 
        default='open_pit',
        verbose_name='نوع معدن'
    )
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='development',
        verbose_name='وضعیت'
    )
    
    # اطلاعات مکانی (مرکز معدن)
    latitude = models.DecimalField(
        max_digits=10, 
        decimal_places=7, 
        null=True, 
        blank=True,
        verbose_name='عرض جغرافیایی'
    )
    longitude = models.DecimalField(
        max_digits=10, 
        decimal_places=7, 
        null=True, 
        blank=True,
        verbose_name='طول جغرافیایی'
    )
    area_hectares = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True, 
        blank=True,
        verbose_name='مساحت (هکتار)'
    )
    
    # محدوده معدن (GeoJSON/KML)
    boundary_geojson = models.JSONField(
        null=True, 
        blank=True, 
        verbose_name='محدوده GeoJSON'
    )
    boundary_file = models.FileField(
        upload_to='mine_boundaries/', 
        null=True, 
        blank=True,
        verbose_name='فایل محدوده'
    )
    
    # GeoServer layer names
    geoserver_boundary_layer = models.CharField(
        max_length=255, 
        null=True, 
        blank=True,
        verbose_name='لایه محدوده در GeoServer'
    )
    geoserver_orthophoto_layer = models.CharField(
        max_length=255, 
        null=True, 
        blank=True,
        verbose_name='لایه ارتوفتو در GeoServer'
    )
    
    # اطلاعات مالکیت
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='mines',
        verbose_name='کاربر مالک'
    )
    owner_company = models.CharField(
        max_length=255, 
        null=True, 
        blank=True, 
        default='',
        verbose_name='نام شرکت مالک'
    )
    
    # توضیحات
    description = models.TextField(
        blank=True,
        verbose_name='توضیحات'
    )
    
    # تاریخ‌ها
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاریخ ایجاد'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='تاریخ بروزرسانی'
    )
    
    class Meta:
        verbose_name = 'معدن'
        verbose_name_plural = 'معادن'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class MineOrthophoto(models.Model):
    """ارتوفتوی معدن (GeoTIFF/ECW)"""
    
    mine = models.ForeignKey(
        Mine, 
        on_delete=models.CASCADE, 
        related_name='orthophotos',
        verbose_name='معدن'
    )
    name = models.CharField(
        max_length=255,
        verbose_name='نام'
    )
    capture_date = models.DateField(
        verbose_name='تاریخ برداشت'
    )
    resolution = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        help_text='وضوح به سانتی‌متر',
        verbose_name='وضوح (cm)'
    )
    
    # فایل ارتوفتو
    file = models.FileField(
        upload_to='orthophotos/',
        verbose_name='فایل'
    )
    file_format = models.CharField(
        max_length=10, 
        choices=[
            ('geotiff', 'GeoTIFF'),
            ('ecw', 'ECW'),
        ],
        verbose_name='فرمت فایل'
    )
    
    # GeoServer
    geoserver_layer = models.CharField(
        max_length=255, 
        null=True, 
        blank=True,
        verbose_name='لایه GeoServer'
    )
    published = models.BooleanField(
        default=False,
        verbose_name='منتشر شده'
    )
    
    # متادیتا
    file_size_mb = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True,
        verbose_name='حجم فایل (MB)'
    )
    bounds = models.JSONField(
        null=True, 
        blank=True,
        help_text='[minx, miny, maxx, maxy]',
        verbose_name='محدوده مختصات'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاریخ ایجاد'
    )
    
    class Meta:
        verbose_name = 'ارتوفتو'
        verbose_name_plural = 'ارتوفتوها'
        ordering = ['-capture_date']
    
    def __str__(self):
        return f"{self.mine.name} - {self.name}"
