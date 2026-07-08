from pydantic import BaseModel, EmailStr, Field
from datetime import date, datetime
from typing import Optional
from enum import Enum


class EstadoAlumnoSchema(str, Enum):
    activo = "activo"
    inactivo = "inactivo"


class AlumnoBase(BaseModel):
    rut: str = Field(..., max_length=12, examples=["12345678-9"])
    nombres: str = Field(..., max_length=100)
    apellido_paterno: str = Field(..., max_length=50)
    apellido_materno: Optional[str] = Field(None, max_length=50)
    fecha_nacimiento: date
    email: Optional[EmailStr] = None
    telefono: Optional[str] = Field(None, max_length=20)
    direccion: Optional[str] = Field(None, max_length=200)


class AlumnoCreate(AlumnoBase):
    pass


class AlumnoUpdate(BaseModel):
    nombres: Optional[str] = None
    apellido_paterno: Optional[str] = None
    apellido_materno: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    email: Optional[EmailStr] = None
    telefono: Optional[str] = None
    direccion: Optional[str] = None
    estado: Optional[EstadoAlumnoSchema] = None


class AlumnoResponse(AlumnoBase):
    id_alumno: str
    estado: EstadoAlumnoSchema
    fecha_creacion: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True