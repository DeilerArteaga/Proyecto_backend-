from fastapi import APIRouter
from schemas.usuario_schema import UsuarioCrear, UsuarioActualizar
from controllers.usuario_controller import (
    listar_usuarios_controller,
    obtener_usuario_controller,
    crear_usuario_controller,
    actualizar_usuario_controller,
    eliminar_usuario_controller
)

router = APIRouter(
    prefix="/api/usuarios",
    tags=["Usuarios"]
)


@router.get("/")
async def listar_usuarios():
    return await listar_usuarios_controller()


@router.get("/{usuario_id}")
async def obtener_usuario(usuario_id: str):  # <-- Cambiado a str
    return await obtener_usuario_controller(usuario_id)


@router.post("/")
async def crear_usuario(usuario: UsuarioCrear):
    return await crear_usuario_controller(usuario)


@router.put("/{usuario_id}")  # <-- Corregido el path para recibir el ID
async def actualizar_usuario(usuario_id: str, datos: UsuarioActualizar):  
    return await actualizar_usuario_controller(usuario_id, datos)


@router.delete("/{usuario_id}")
async def eliminar_usuario(usuario_id: str):  
    return await eliminar_usuario_controller(usuario_id)