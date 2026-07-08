from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.alumno import AlumnoRepository
from app.schemas.alumno import AlumnoCreate, AlumnoUpdate


class AlumnoService:

    def __init__(self, db: Session):
        self.repository = AlumnoRepository(db)

    def listar_alumnos(self, skip: int = 0, limit: int = 100):
        return self.repository.get_all(skip, limit)

    def obtener_alumno(self, id_alumno: str):
        alumno = self.repository.get_by_id(id_alumno)
        if not alumno:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Alumno no encontrado")
        return alumno

    def crear_alumno(self, alumno_data: AlumnoCreate):
        if self.repository.get_by_rut(alumno_data.rut):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ya existe un alumno con ese RUT")
        return self.repository.create(alumno_data)

    def actualizar_alumno(self, id_alumno: str, alumno_data: AlumnoUpdate):
        alumno_db = self.obtener_alumno(id_alumno)
        return self.repository.update(alumno_db, alumno_data)

    def eliminar_alumno(self, id_alumno: str):
        alumno_db = self.obtener_alumno(id_alumno)
        self.repository.delete(alumno_db)
        return {"mensaje": "Alumno eliminado correctamente"}