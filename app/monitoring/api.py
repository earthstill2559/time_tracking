
from ninja import Router
from .models import ServerMetric
from .schema import (
    ServerMetricSchema,
    ServerMetricCreateSchema,
)

router = Router(tags=["Monitoring"])


@router.post("/", response=ServerMetricSchema)
def create_metric(request, data: ServerMetricCreateSchema):

    metric = ServerMetric.objects.create(**data.dict())

    return metric
