from django.db import models

class Server(models.Model):
    name        = models.CharField(max_length=100)
    ip_address  = models.GenericIPAddressField()
    port        = models.PositiveIntegerField(default=22)
    username    = models.CharField(max_length=100)
    password    = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class ServerConfig(models.Model):
    server_id   = models.IntegerField(unique=True)
    interval    = models.PositiveIntegerField(default=5)
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
