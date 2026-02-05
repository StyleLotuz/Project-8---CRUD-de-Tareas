from .routers import tasks
from fastapi import FastAPI

app = FastAPI(
    title="CRUD Completo de Tareas",
    description="""
    Es un CRUD completo para verificar que me estoy convirtiendo en esa persona que voy 
    a ser el resto del año el que gana mucho y aprende mucho mas, nada que ver con el yo 
    anterior.
    """
)

app.include_router(tasks.router)