from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.alumno import AlumnoCreate, AlumnoUpdate, AlumnoResponse
from app.services.alumno import AlumnoService

alumno_router = APIRouter()


@alumno_router.post("/", response_model=AlumnoResponse, status_code=201)
def crear_alumno(alumno: AlumnoCreate, db: Session = Depends(get_db)):
    return AlumnoService(db).crear_alumno(alumno)


@alumno_router.get("/", response_model=list[AlumnoResponse])
def listar_alumnos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return AlumnoService(db).listar_alumnos(skip, limit)


@alumno_router.get("/{id_alumno}", response_model=AlumnoResponse)
def obtener_alumno(id_alumno: str, db: Session = Depends(get_db)):
    return AlumnoService(db).obtener_alumno(id_alumno)


@alumno_router.put("/{id_alumno}", response_model=AlumnoResponse)
def actualizar_alumno(id_alumno: str, alumno: AlumnoUpdate, db: Session = Depends(get_db)):
    return AlumnoService(db).actualizar_alumno(id_alumno, alumno)


@alumno_router.delete("/{id_alumno}")
def eliminar_alumno(id_alumno: str, db: Session = Depends(get_db)):
    return AlumnoService(db).eliminar_alumno(id_alumno)