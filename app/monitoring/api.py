
from datetime import timedelta
from uuid import UUID

from celery.result import AsyncResult
from django.utils import timezone
from kombu.exceptions import OperationalError
from ninja import Query, Router
from ninja.errors import HttpError
from redis.exceptions import RedisError

from config.celery import app as celery_app
from .tasks import summarize_metrics
from .models import ServerMetric
from .schema import (
    ServerMetricSchema,
    ServerMetricCreateSchema,
)

router = Router(tags=["Monitoring"])


@router.get("/", response=list[ServerMetricSchema])
def list_metrics(request, server_id: int | None = None, limit: int = Query(100, ge=1, le=1000)):
    """Return the newest metrics, optionally filtered by server ID."""
    metrics = ServerMetric.objects.all()
    if server_id is not None:
        metrics = metrics.filter(server_id=server_id)
    return metrics.order_by("-created_at", "-id")[:limit]


@router.post("/", response=ServerMetricSchema)
def create_metric(request, data: ServerMetricCreateSchema):

    metric = ServerMetric.objects.create(**data.dict())

    return metric


@router.post("/summary/", response={202: dict})
def queue_summary(
    request,
    hours: int = Query(24, ge=1, le=720),
    server_id: int | None = None,
):
    """Queue a metrics summary for the last 1–720 hours."""
    end_at = timezone.now()
    start_at = end_at - timedelta(hours=hours)
    try:
        task = summarize_metrics.apply_async(
            args=[start_at.isoformat(), end_at.isoformat(), server_id],
            retry=False,
        )
    except (OperationalError, RedisError):
        raise HttpError(503, "Task queue is temporarily unavailable")
    return 202, {"task_id": task.id, "status": "queued"}


@router.get("/summary/{task_id}/", response=dict)
def summary_status(request, task_id: UUID):
    """PENDING can also mean an unknown or expired task ID."""
    task = AsyncResult(str(task_id), app=celery_app)
    try:
        state = task.state
        response = {"task_id": str(task_id), "status": state}
        if state == "SUCCESS":
            response["result"] = task.result
        elif state == "FAILURE":
            response["error"] = "Summary failed; check worker logs"
        return response
    except RedisError:
        raise HttpError(503, "Task results are temporarily unavailable")
