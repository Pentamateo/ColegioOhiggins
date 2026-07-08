from sqlalchemy.orm import Session
from app.models.asignatura import Asignatura
from app.schemas.asignatura import AsignaturaCreate, AsignaturaUpdate


class AsignaturaRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100):
        return self.db.query(Asignatura).offset(skip).limit(limit).all()

    def get_by_id(self, id_asignatura: str):
        return self.db.query(Asignatura).filter(Asignatura.id_asignatura == id_asignatura).first()

    def get_by_codigo(self, codigo: str):
        return self.db.query(Asignatura).filter(Asignatura.codigo == codigo).first()

    def create(self, asignatura_data: AsignaturaCreate):
        nueva_asignatura = Asignatura(**asignatura_data.model_dump())
        self.db.add(nueva_asignatura)
        self.db.commit()
        self.db.refresh(nueva_asignatura)
        return nueva_asignatura

    def update(self, asignatura_db: Asignatura, asignatura_data: AsignaturaUpdate):
        for campo, valor in asignatura_data.model_dump(exclude_unset=True).items():
            setattr(asignatura_db, campo, valor)
        self.db.commit()
        self.db.refresh(asignatura_db)
        return asignatura_db

    def delete(self, asignatura_db: Asignatura):
        self.db.delete(asignatura_db)
        self.db.commit()