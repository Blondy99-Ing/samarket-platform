"""
URL configuration for samarket_backend project.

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
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('auth_service.auth_service.urls')),




    #route pour ma visualisation bd postgre
    path("explorer/", include("explorer.urls")),

    #path('api/market/', include('marketplace_service.marketplace_service.urls')),
   # path('api/boutique/', include('boutique_service.boutique_service.urls')),
    #path('api/immo/', include('immobilier_service.immobilier_service.urls')),
    #path('api/chat/', include('chat_service.chat_service.urls')),
    #path('api/pay/', include('payment_service.payment_service.urls')),
    #path('api/migrate/', include('migration_service.urls')),
]
