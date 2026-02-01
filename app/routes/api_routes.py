from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.videojuegos_repository import VideojuegosRepository
from app.schemas.videojuegos_schemas import VideojuegoCreate, VideojuegoUpdate, VideojuegoResponse
from typing import List

router = APIRouter(prefix="/api/videojuegos", tags=["API"])

def get_db():
    from main import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=VideojuegoResponse, status_code=status.HTTP_201_CREATED)
def crear_videojuego(datos: VideojuegoCreate, db: Session = Depends(get_db)):
    videojuego = VideojuegosRepository.crear(db, datos.model_dump())
    return VideojuegoResponse.model_validate(videojuego)

@router.get("/", response_model=List[VideojuegoResponse])
def listar_videojuegos(db: Session = Depends(get_db)):
    videojuegos = VideojuegosRepository.obtener_todos(db)
    return [VideojuegoResponse.model_validate(v) for v in videojuegos]

@router.get("/{id}", response_model=VideojuegoResponse)
def obtener_videojuego(id: int, db: Session = Depends(get_db)):
    videojuego = VideojuegosRepository.obtener_por_id(db, id)
    if not videojuego:
        raise HTTPException(status_code=404, detail="No encontrado")
    return VideojuegoResponse.model_validate(videojuego)

@router.put("/{id}", response_model=VideojuegoResponse)
def actualizar_videojuego(id: int, datos: VideojuegoUpdate, db: Session = Depends(get_db)):
    videojuego = VideojuegosRepository.actualizar(db, id, datos.model_dump(exclude_unset=True))
    if not videojuego:
        raise HTTPException(status_code=404, detail="No encontrado")
    return VideojuegoResponse.model_validate(videojuego)

@router.delete("/{id}")
def eliminar_videojuego(id: int, db: Session = Depends(get_db)):
    resultado = VideojuegosRepository.eliminar(db, id)
    if not resultado:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"mensaje": "Eliminado correctamente"}