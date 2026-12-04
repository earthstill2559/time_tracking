from django.db import models


class ServerMetric(models.Model):

    server_id   = models.IntegerField()
    cpu_usage   = models.FloatField()
    ram_usage   = models.FloatField()
    disk_usage  = models.FloatField()
    network_in  = models.FloatField(default=0)
    network_out = models.FloatField(default=0)
    created_at  = models.DateTimeField()

    class Meta:
        indexes = [
            models.Index(fields=["server_id", "created_at"]),
        ]