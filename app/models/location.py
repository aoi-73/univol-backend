from sqlalchemy import Column, Integer, String
from ..database import Base

class Ubicacion(Base):
    __tablename__ = "ubicacion"
    id_ubicacion = Column(Integer, primary_key=True, index=True)
    ciudad = Column(String(100))
    direccion = Column(String(255))
