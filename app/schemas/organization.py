from pydantic import BaseModel
from typing import Optional

class OrganizacionBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None

class OrganizacionCreate(OrganizacionBase):
    contrasena: str

class OrganizacionResponse(OrganizacionBase):
    id_organizacion: int

    class Config:
        orm_mode = True
