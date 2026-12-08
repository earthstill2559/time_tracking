
from ninja import Query, Router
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
