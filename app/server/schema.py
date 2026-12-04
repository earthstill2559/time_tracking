from ninja import Schema
from datetime import datetime
from typing import Optional

class ServerSchema(Schema): ##GET##
    id      :int
    name    : str
    hostname: str
    ip_address  : str
    description : Optional[str]
    is_active   : bool
    created_at  : datetime
    updated_at  : datetime

class ServerCreateSchema(Schema): ##POST##
    name        : str
    hostname    : str
    ip_address  : str
    description : Optional[str]

class ServerUpdateSchema(Schema): ##PATCH##
    name        : Optional[str]
    hostname    : Optional[str]
    ip_address  : Optional[str]
    description : Optional[str]
    is_active   : Optional[bool]    


class ServerConfigSchema(Schema): ###GET##
    id: int
    server_id: int
    interval: int
    is_active: bool
    created_at: datetime
    updated_at: datetime


class ServerConfigCreateSchema(Schema): ###POST##
    server_id: int
    interval: int = 5
    is_active: bool = True


class ServerConfigUpdateSchema(Schema): ###PATCH##
    interval: Optional[int] = None
    is_active: Optional[bool] = None