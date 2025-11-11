from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EventoCreate(BaseModel):
    id_organizacion: int
    id_categoria: Optional[int] = None
    id_ubicacion: Optional[int] = None
    titulo: str
    descripcion: Optional[str] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    cupos: Optional[int] = 0

class EventoRead(BaseModel):
    id_evento: int
    id_organizacion: int
    titulo: str
    descripcion: Optional[str]
    fecha_inicio: Optional[datetime]
    fecha_fin: Optional[datetime]
    cupos: Optional[int]

    class Config:
        orm_mode = True
