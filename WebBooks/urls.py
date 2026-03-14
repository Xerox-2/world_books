from django.contrib import admin
from django.urls import path, include
from catalog import views

# Добавлено для показа картинок
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalog.urls')),  # Все маршруты из catalog/urls.py
    path('accounts/', include('django.contrib.auth.urls')),  # Маршруты аутентификации
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)