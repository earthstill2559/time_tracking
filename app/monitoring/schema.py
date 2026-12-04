
from ninja import Schema
from datetime import datetime


class ServerMetricSchema(Schema):
    id: int
    server_id: int
    cpu_usage: float
    ram_usage: float
    disk_usage: float
    network_in: float
    network_out: float
    created_at: datetime


class ServerMetricCreateSchema(Schema):
    server_id: int
    cpu_usage: float
    ram_usage: float
    disk_usage: float
    network_in: float = 0
    network_out: float = 0
    created_at: datetime


class ServerMetricSummarySchema(Schema):
    server_id: int
    avg_cpu: float
    avg_ram: float
    avg_disk: float
