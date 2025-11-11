from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum, func
from ..database import Base
import enum

class EstadoPostulacion(str, enum.Enum):
    PENDIENTE = "PENDIENTE"
    ACEPTADO = "ACEPTADO"
    RECHAZADO = "RECHAZADO"

class Postulacion(Base):
    __tablename__ = "postulacion"
    id_postulacion = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)
    id_evento = Column(Integer, ForeignKey("evento_solidario.id_evento"), nullable=False)
    fecha_postulacion = Column(DateTime, server_default=func.now())
    estado = Column(Enum(EstadoPostulacion), default=EstadoPostulacion.PENDIENTE)
