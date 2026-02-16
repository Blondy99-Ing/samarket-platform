"""
URL configuration for auth_service project.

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
import os
from django.contrib import admin
from django.urls import path, include

# 🔁 Mode Gateway ou Microservice autonome
IS_GATEWAY_MODE = os.getenv("GATEWAY_MODE", "False") == "True"

urlpatterns = [
    path('admin/', admin.site.urls),
]

if IS_GATEWAY_MODE:
    # Mode intégré à la Gateway SAMarket
    urlpatterns += [
        path('api/auth/', include('auth_service.users.urls')),
    ]
else:
    # Mode autonome (développement local)
    urlpatterns += [
        path('api/users/', include('users.urls')),

        #route pour ma visualisation bd postgre
    path("explorer/", include("explorer.urls")),
    ]
