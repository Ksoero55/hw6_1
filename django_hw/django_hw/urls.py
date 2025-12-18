"""
URL configuration for django_hw project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from hw1 import views  # Импортируем views из приложения catalog

urlpatterns = [
    path('admin/', admin.site.urls),
    # Маршруты для catalog (раньше были в catalog/urls.py)
    path('catalog/', views.PhoneListView.as_view(), name='catalog_list'),  # /catalog/ — список телефонов
    path('catalog/<slug:slug>/', views.PhoneDetailView.as_view(), name='phone_detail'),  # /catalog/<slug>/ — детали телефона
]

# Для медиа-файлов (изображений) в режиме DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)