from pydantic import BaseModel
from typing import List, Optional
from datetime import date


# Cada producto dentro de un alquiler: qué carpa y cuántas unidades
class ProductoAlquilado(BaseModel):
    carpa_id: str
    nombre: str 
    cantidad: int


class AlquilerBase(BaseModel):
    cliente: str
    productos: List[ProductoAlquilado]
    fecha_inicio: date
    fecha_fin: date
    estado: str = "activo"  


class AlquilerResponse(AlquilerBase):
    id: str

    class Config:
        from_attributes = True


# Helper: traduce el documento nativo de Mongo al JSON estándar para el frontend
def alquiler_helper(alquiler) -> dict:
    return {
        "id": str(alquiler["_id"]),
        "cliente": alquiler["cliente"],
        "productos": alquiler["productos"],
        "fecha_inicio": alquiler["fecha_inicio"],
        "fecha_fin": alquiler["fecha_fin"],
        "estado": alquiler["estado"]
    }
