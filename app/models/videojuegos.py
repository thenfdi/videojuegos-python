from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Videojuego(Base):
    __tablename__ = "videojuegos"
    
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False, index=True)
    año = Column(Integer, nullable=False)
    consola = Column(String(100), nullable=False)
    genero = Column(String(100), nullable=False)
    desarrollador = Column(String(200))
    precio = Column(Float)