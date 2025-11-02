from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """Extended User Model"""
    ROLE_CHOICES = [
        ('admin', 'مدیر'),
        ('engineer', 'کارشناس'),
        ('viewer', 'مشاهده‌گر'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='viewer')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    organization = models.CharField(max_length=100, blank=True, null=True)
    
    class Meta:
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'
    
    def __str__(self):
        return self.get_full_name() or self.username
