from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Enum, func
from ..database import Base
import enum

class EstadoEvento(str, enum.Enum):
    ACTIVO = "ACTIVO"
    FINALIZADO = "FINALIZADO"
    CANCELADO = "CANCELADO"

class EventoSolidario(Base):
    __tablename__ = "evento_solidario"
    id_evento = Column(Integer, primary_key=True, index=True)
    id_organizacion = Column(Integer, ForeignKey("organizacion.id_organizacion"), nullable=False)
    id_categoria = Column(Integer, ForeignKey("categoria.id_categoria"))
    id_ubicacion = Column(Integer, ForeignKey("ubicacion.id_ubicacion"))
    titulo = Column(String(150), nullable=False)
    descripcion = Column(Text)
    fecha_inicio = Column(DateTime)
    fecha_fin = Column(DateTime)
    cupos = Column(Integer, default=0)
    estado = Column(Enum(EstadoEvento), default=EstadoEvento.ACTIVO)
    created_at = Column(DateTime, server_default=func.now())
