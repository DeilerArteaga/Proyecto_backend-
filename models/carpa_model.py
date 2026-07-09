from pydantic import BaseModel, Field
from typing import Optional

# 1. Este modelo define qué datos se necesitan para CREAR o MODIFICAR una carpa desde Ionic
class CarpaBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None  # Opcional, tal como lo tenías antes
    precio: float
    cantidad_total: int  # Cuántas unidades hay en total (ej: 10 carpas de 6x6)
    stock_actual: int    # Cuántas hay disponibles ahora mismo (se descuenta con los alquileres)

# 2. Este modelo define cómo la API le va a RESPONDER a Ionic (incluyendo el ID)
class CarpaResponse(CarpaBase):
    id: str  # Convertiremos el ObjectId de Mongo a un String común para el Frontend

    class Config:
        from_attributes = True


# 3. Función auxiliar (Helper) indispensable para MongoDB:
# Transforma el formato nativo de Mongo (_id) al formato JSON estándar que espera tu Ionic (id)
def carpa_helper(carpa) -> dict:
    return {
        "id": str(carpa["_id"]),
        "nombre": carpa["nombre"],
        "descripcion": carpa.get("descripcion", ""),
        "precio": carpa["precio"],
        "cantidad_total": carpa["cantidad_total"],
        "stock_actual": carpa["stock_actual"]
    }
