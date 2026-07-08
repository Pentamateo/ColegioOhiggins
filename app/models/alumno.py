import uuid
from sqlalchemy import Column, String, Date, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum


class EstadoAlumno(str, enum.Enum):
    activo = "activo"
    inactivo = "inactivo"


class Alumno(Base):
    __tablename__ = "alumnos"

    id_alumno = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    rut = Column(String(12), unique=True, nullable=False, index=True)
    nombres = Column(String(100), nullable=False)
    apellido_paterno = Column(String(50), nullable=False)
    apellido_materno = Column(String(50), nullable=True)
    fecha_nacimiento = Column(Date, nullable=False)
    email = Column(String(100), nullable=True)
    telefono = Column(String(20), nullable=True)
    direccion = Column(String(200), nullable=True)
    estado = Column(Enum(EstadoAlumno), default=EstadoAlumno.activo)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())
    fecha_actualizacion = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )