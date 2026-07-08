from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.asignatura import AsignaturaCreate, AsignaturaUpdate, AsignaturaResponse
from app.services.asignatura import AsignaturaService

asignatura_router = APIRouter()


@asignatura_router.post("/", response_model=AsignaturaResponse, status_code=201)
def crear_asignatura(asignatura: AsignaturaCreate, db: Session = Depends(get_db)):
    return AsignaturaService(db).crear_asignatura(asignatura)


@asignatura_router.get("/", response_model=list[AsignaturaResponse])
def listar_asignaturas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return AsignaturaService(db).listar_asignaturas(skip, limit)


@asignatura_router.get("/{id_asignatura}", response_model=AsignaturaResponse)
def obtener_asignatura(id_asignatura: str, db: Session = Depends(get_db)):
    return AsignaturaService(db).obtener_asignatura(id_asignatura)


@asignatura_router.put("/{id_asignatura}", response_model=AsignaturaResponse)
def actualizar_asignatura(id_asignatura: str, asignatura: AsignaturaUpdate, db: Session = Depends(get_db)):
    return AsignaturaService(db).actualizar_asignatura(id_asignatura, asignatura)


@asignatura_router.delete("/{id_asignatura}")
def eliminar_asignatura(id_asignatura: str, db: Session = Depends(get_db)):
    return AsignaturaService(db).eliminar_asignatura(id_asignatura)