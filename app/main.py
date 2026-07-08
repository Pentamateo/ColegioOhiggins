from fastapi import FastAPI
from app.database import Base, engine
from app.routes.alumno import alumno_router
from app.routes.asignatura import asignatura_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema de Gestión Estudiantil - Colegio Bernardo O'Higgins")

app.include_router(alumno_router, prefix="/alumnos", tags=["Alumnos"])
app.include_router(asignatura_router, prefix="/asignaturas", tags=["Asignaturas"])