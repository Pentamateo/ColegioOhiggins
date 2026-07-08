from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from enum import Enum


class EstadoAsignaturaSchema(str, Enum):
    activa = "activa"
    inactiva = "inactiva"


class AsignaturaBase(BaseModel):
    nombre: str = Field(..., max_length=80, examples=["Matemática"])
    codigo: str = Field(..., max_length=20, examples=["MAT-01"])
    nivel_aplicable: Optional[str] = Field(None, max_length=30)
    descripcion: Optional[str] = None


class AsignaturaCreate(AsignaturaBase):
    pass


class AsignaturaUpdate(BaseModel):
    nombre: Optional[str] = None
    codigo: Optional[str] = None
    nivel_aplicable: Optional[str] = None
    descripcion: Optional[str] = None
    estado: Optional[EstadoAsignaturaSchema] = None


class AsignaturaResponse(AsignaturaBase):
    id_asignatura: str
    estado: EstadoAsignaturaSchema
    fecha_creacion: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True