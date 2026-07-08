from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.asignatura import AsignaturaRepository
from app.schemas.asignatura import AsignaturaCreate, AsignaturaUpdate


class AsignaturaService:

    def __init__(self, db: Session):
        self.repository = AsignaturaRepository(db)

    def listar_asignaturas(self, skip: int = 0, limit: int = 100):
        return self.repository.get_all(skip, limit)

    def obtener_asignatura(self, id_asignatura: str):
        asignatura = self.repository.get_by_id(id_asignatura)
        if not asignatura:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Asignatura no encontrada")
        return asignatura

    def crear_asignatura(self, asignatura_data: AsignaturaCreate):
        if self.repository.get_by_codigo(asignatura_data.codigo):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ya existe una asignatura con ese código")
        return self.repository.create(asignatura_data)

    def actualizar_asignatura(self, id_asignatura: str, asignatura_data: AsignaturaUpdate):
        asignatura_db = self.obtener_asignatura(id_asignatura)
        return self.repository.update(asignatura_db, asignatura_data)

    def eliminar_asignatura(self, id_asignatura: str):
        asignatura_db = self.obtener_asignatura(id_asignatura)
        self.repository.delete(asignatura_db)
        return {"mensaje": "Asignatura eliminada correctamente"}