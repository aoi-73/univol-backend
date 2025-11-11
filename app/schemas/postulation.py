from pydantic import BaseModel
from datetime import datetime

class PostulacionCreate(BaseModel):
    id_usuario: int
    id_evento: int

class PostulacionRead(BaseModel):
    id_postulacion: int
    id_usuario: int
    id_evento: int
    fecha_postulacion: datetime
    estado: str

    class Config:
        orm_mode = True
