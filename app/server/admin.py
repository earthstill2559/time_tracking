from django.contrib import admin

from .models import Server, ServerConfig


@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ("name", "ip_address", "port", "username")
    search_fields = ("name", "ip_address", "username")


@admin.register(ServerConfig)
class ServerConfigAdmin(admin.ModelAdmin):
    list_display = ("server_id", "interval", "is_active", "updated_at")
    list_filter = ("is_active",)
