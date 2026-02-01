from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.repositories.videojuegos_repository import VideojuegosRepository
from typing import Optional

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

def get_db():
    from main import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_class=HTMLResponse)
async def inicio(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.get("/videojuegos", response_class=HTMLResponse)
async def listar(request: Request, db: Session = Depends(get_db)):
    videojuegos = VideojuegosRepository.obtener_todos(db)
    return templates.TemplateResponse("lista.html", {
        "request": request,
        "videojuegos": videojuegos
    })

@router.get("/videojuegos/nuevo", response_class=HTMLResponse)
async def formulario_nuevo(request: Request):
    return templates.TemplateResponse("formulario.html", {
        "request": request,
        "videojuego": None
    })

@router.post("/videojuegos/nuevo")
async def crear(
    titulo: str = Form(...),
    año: int = Form(...),
    consola: str = Form(...),
    genero: str = Form(...),
    desarrollador: Optional[str] = Form(None),
    precio: Optional[float] = Form(None),
    db: Session = Depends(get_db)
):
    datos = {
        "titulo": titulo,
        "año": año,
        "consola": consola,
        "genero": genero,
        "desarrollador": desarrollador,
        "precio": precio
    }
    VideojuegosRepository.crear(db, datos)
    return RedirectResponse(url="/videojuegos", status_code=303)

@router.get("/videojuegos/editar/{id}", response_class=HTMLResponse)
async def formulario_editar(id: int, request: Request, db: Session = Depends(get_db)):
    videojuego = VideojuegosRepository.obtener_por_id(db, id)
    return templates.TemplateResponse("formulario.html", {
        "request": request,
        "videojuego": videojuego
    })

@router.post("/videojuegos/editar/{id}")
async def actualizar(
    id: int,
    titulo: str = Form(...),
    año: int = Form(...),
    consola: str = Form(...),
    genero: str = Form(...),
    desarrollador: Optional[str] = Form(None),
    precio: Optional[float] = Form(None),
    db: Session = Depends(get_db)
):
    datos = {
        "titulo": titulo,
        "año": año,
        "consola": consola,
        "genero": genero,
        "desarrollador": desarrollador,
        "precio": precio
    }
    VideojuegosRepository.actualizar(db, id, datos)
    return RedirectResponse(url="/videojuegos", status_code=303)

@router.get("/videojuegos/eliminar/{id}")
async def eliminar(id: int, db: Session = Depends(get_db)):
    VideojuegosRepository.eliminar(db, id)
    return RedirectResponse(url="/videojuegos", status_code=303)