from sqlalchemy import Column, Integer, String, Text, ForeignKey
from ..database import Base

class Organizacion(Base):
    __tablename__ = "organizacion"
    id_organizacion = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuario.id_usuario"), nullable=False)
    nombre_org = Column(String(150), nullable=False)
    descripcion = Column(Text)
    telefono = Column(String(25))
    sitio_web = Column(String(255))
