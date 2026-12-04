
from ninja import Router
from .models import Server
from .schema import (
    ServerSchema,
    ServerCreateSchema,
)

router = Router(tags=["Servers"])


@router.get("/", response=list[ServerSchema])
def list_servers(request):
    return Server.objects.all()


@router.post("/", response=ServerSchema)
def create_server(request, data: ServerCreateSchema):

    server = Server.objects.create(**data.dict())

    return server
