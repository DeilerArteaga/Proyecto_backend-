from pydantic import BaseModel, EmailStr
from typing import Optional

# 1. Este modelo define qué datos se necesitan para CREAR un usuario (incluye password)
class UsuarioBase(BaseModel):
    nombre: str
    correo: str  # Puedes usar EmailStr si tienes instalada la librería pydantic[email]
    edad: int
    telefono: str
    password: str

# 2. Este modelo define cómo la API le responde a Ionic (¡OCULTAMOS la contraseña por seguridad!)
class UsuarioResponse(BaseModel):
    id: str
    nombre: str
    correo: str
    edad: int
    telefono: str

    class Config:
        from_attributes = True


# 3. Función auxiliar (Helper) indispensable para MongoDB:
# Traduce el documento nativo de Mongo al JSON estándar para Angular
def usuario_helper(usuario) -> dict:
    return {
        "id": str(usuario["_id"]),
        "nombre": usuario["nombre"],
        "correo": usuario["correo"],
        "edad": usuario["edad"],
        "telefono": usuario["telefono"]
        # No incluimos el password aquí para evitar enviarlo de vuelta al frontend
    }