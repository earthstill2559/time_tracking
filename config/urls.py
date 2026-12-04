"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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

from ninja import NinjaAPI

from app.server.api import router as server_router
from app.monitoring.api import router as monitoring_router
api = NinjaAPI(title="Server Monitoring API")

api.add_router("/servers/", server_router)
api.add_router("/monitoring/", monitoring_router)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', api.urls),
]
