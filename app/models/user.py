from sqlalchemy import Column, Integer, String, Enum, DateTime, func
from ..database import Base
import enum

class TipoUsuario(str, enum.Enum):
    VOLUNTARIO = "VOLUNTARIO"
    ORGANIZACION = "ORGANIZACION"

class Usuario(Base):
    __tablename__ = "usuario"
    id_usuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    tipo = Column(Enum(TipoUsuario), default=TipoUsuario.VOLUNTARIO)
    fecha_registro = Column(DateTime, server_default=func.now())
