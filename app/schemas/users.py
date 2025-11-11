from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum
from datetime import datetime

class TipoUsuario(str, Enum):
    VOLUNTARIO = "VOLUNTARIO"
    ORGANIZACION = "ORGANIZACION"

class UsuarioCreate(BaseModel):
    nombre: str
    apellido: Optional[str] = None
    email: EmailStr
    password: str
    tipo: TipoUsuario = TipoUsuario.VOLUNTARIO

class UsuarioRead(BaseModel):
    id_usuario: int
    nombre: str
    apellido: Optional[str]
    email: EmailStr
    tipo: TipoUsuario
    fecha_registro: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
