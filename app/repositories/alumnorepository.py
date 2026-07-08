from sqlalchemy.orm import Session
from app.models.alumno import Alumno
from app.schemas.alumno import AlumnoCreate, AlumnoUpdate


class AlumnoRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100):
        return self.db.query(Alumno).offset(skip).limit(limit).all()

    def get_by_id(self, id_alumno: str):
        return self.db.query(Alumno).filter(Alumno.id_alumno == id_alumno).first()

    def get_by_rut(self, rut: str):
        return self.db.query(Alumno).filter(Alumno.rut == rut).first()

    def create(self, alumno_data: AlumnoCreate):
        nuevo_alumno = Alumno(**alumno_data.model_dump())
        self.db.add(nuevo_alumno)
        self.db.commit()
        self.db.refresh(nuevo_alumno)
        return nuevo_alumno

    def update(self, alumno_db: Alumno, alumno_data: AlumnoUpdate):
        for campo, valor in alumno_data.model_dump(exclude_unset=True).items():
            setattr(alumno_db, campo, valor)
        self.db.commit()
        self.db.refresh(alumno_db)
        return alumno_db

    def delete(self, alumno_db: Alumno):
        self.db.delete(alumno_db)
        self.db.commit()