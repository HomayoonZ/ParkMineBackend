from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API endpoints
    path('api/', include('accounts.urls')),  
    path('api/', include('mines.urls')),
    path('api/', include('spatial_data.urls')),
    path('api/', include('dashboard.urls')),
    path('api/dashboard/', include('dashboard.urls')), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
