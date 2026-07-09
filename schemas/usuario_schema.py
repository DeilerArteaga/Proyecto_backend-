from pydantic import BaseModel


class UsuarioCrear(BaseModel):
    nombre: str
    correo: str
    edad: int
    telefono: str
    password: str


class UsuarioActualizar(BaseModel):
    nombre: str
    correo: str
    edad: int
    telefono: str
    password: str