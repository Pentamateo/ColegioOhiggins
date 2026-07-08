import uuid
from sqlalchemy import Column, String, Text, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum


class EstadoAsignatura(str, enum.Enum):
    activa = "activa"
    inactiva = "inactiva"


class Asignatura(Base):
    __tablename__ = "asignaturas"

    id_asignatura = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    nombre = Column(String(80), nullable=False)
    codigo = Column(String(20), unique=True, nullable=False, index=True)
    nivel_aplicable = Column(String(30), nullable=True)
    descripcion = Column(Text, nullable=True)
    estado = Column(Enum(EstadoAsignatura), default=EstadoAsignatura.activa)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())
    fecha_actualizacion = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )