from pydantic import BaseModel, Field
from typing import Optional

class VideojuegoCreate(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=200)
    año: int = Field(..., ge=1970, le=2030)
    consola: str = Field(..., min_length=1, max_length=100)
    genero: str = Field(..., min_length=1, max_length=100)
    desarrollador: Optional[str] = Field(None, max_length=200)
    precio: Optional[float] = Field(None, ge=0)

class VideojuegoUpdate(BaseModel):
    titulo: Optional[str] = Field(None, min_length=1, max_length=200)
    año: Optional[int] = Field(None, ge=1970, le=2030)
    consola: Optional[str] = Field(None, min_length=1, max_length=100)
    genero: Optional[str] = Field(None, min_length=1, max_length=100)
    desarrollador: Optional[str] = Field(None, max_length=200)
    precio: Optional[float] = Field(None, ge=0)

class VideojuegoResponse(BaseModel):
    id: int
    titulo: str
    año: int
    consola: str
    genero: str
    desarrollador: Optional[str]
    precio: Optional[float]
    
    class Config:
        from_attributes = True