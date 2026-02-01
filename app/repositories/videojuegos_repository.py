from sqlalchemy.orm import Session
from app.models.videojuegos import Videojuego
from typing import List, Optional

class VideojuegosRepository:
    
    @staticmethod
    def crear(db: Session, datos: dict) -> Videojuego:
        nuevo = Videojuego(**datos)
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo
    
    @staticmethod
    def obtener_todos(db: Session) -> List[Videojuego]:
        return db.query(Videojuego).all()
    
    @staticmethod
    def obtener_por_id(db: Session, id: int) -> Optional[Videojuego]:
        return db.query(Videojuego).filter(Videojuego.id == id).first()
    
    @staticmethod
    def actualizar(db: Session, id: int, datos: dict) -> Optional[Videojuego]:
        videojuego = db.query(Videojuego).filter(Videojuego.id == id).first()
        if videojuego:
            for campo, valor in datos.items():
                if valor is not None:
                    setattr(videojuego, campo, valor)
            db.commit()
            db.refresh(videojuego)
        return videojuego
    
    @staticmethod
    def eliminar(db: Session, id: int) -> bool:
        videojuego = db.query(Videojuego).filter(Videojuego.id == id).first()
        if videojuego:
            db.delete(videojuego)
            db.commit()
            return True
        return False