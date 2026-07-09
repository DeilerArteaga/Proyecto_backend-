from pydantic import BaseModel
from typing import List
from datetime import date


class ProductoAlquiladoInput(BaseModel):
    carpa_id: str
    cantidad: int


class AlquilerCrear(BaseModel):
    cliente: str
    productos: List[ProductoAlquiladoInput] 
    fecha_inicio: date
    fecha_fin: date
