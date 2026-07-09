from pydantic import BaseModel
from typing import Optional

class CarpaCrear(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    cantidad_total: int
    
class CarpaActualizar(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    cantidad_total: int
    