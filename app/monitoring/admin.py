from django.contrib import admin

from .models import ServerMetric


@admin.register(ServerMetric)
class ServerMetricAdmin(admin.ModelAdmin):
    list_display = ("server_id", "cpu_usage", "ram_usage", "disk_usage", "created_at")
    list_filter = ("created_at",)
    search_fields = ("=server_id",)
