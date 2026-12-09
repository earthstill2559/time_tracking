from datetime import datetime

from celery import shared_task
from django.db.utils import OperationalError
from django.db.models import Avg, Count

from .models import ServerMetric


@shared_task(
    autoretry_for=(OperationalError,), retry_backoff=True,
    retry_kwargs={"max_retries": 3},
)
def summarize_metrics(start_at, end_at, server_id=None):
    """Summarize a fixed, half-open time window in the metrics database."""
    metrics = ServerMetric.objects.filter(
        created_at__gte=datetime.fromisoformat(start_at),
        created_at__lt=datetime.fromisoformat(end_at),
    )
    if server_id is not None:
        metrics = metrics.filter(server_id=server_id)
    rows = metrics.values("server_id").annotate(
        sample_count=Count("id"),
        avg_cpu=Avg("cpu_usage"),
        avg_ram=Avg("ram_usage"),
        avg_disk=Avg("disk_usage"),
    ).order_by("server_id")
    return {"start_at": start_at, "end_at": end_at, "servers": list(rows)}
