from fastapi import APIRouter
from schemas.alquiler_schema import AlquilerCrear
from controllers.alquiler_controller import (
    listar_alquileres_controller,
    obtener_alquiler_controller,
    crear_alquiler_controller,
    finalizar_alquiler_controller,
    eliminar_alquiler_controller
)

router = APIRouter(
    prefix="/api/alquileres",
    tags=["Alquileres"]
)


@router.get("/")
async def listar_alquileres():
    return await listar_alquileres_controller()


@router.get("/{alquiler_id}")
async def obtener_alquiler(alquiler_id: str):
    return await obtener_alquiler_controller(alquiler_id)


@router.post("/")
async def crear_alquiler(alquiler: AlquilerCrear):
    return await crear_alquiler_controller(alquiler)


@router.put("/{alquiler_id}/finalizar")
async def finalizar_alquiler(alquiler_id: str):
    return await finalizar_alquiler_controller(alquiler_id)


@router.delete("/{alquiler_id}")
async def eliminar_alquiler(alquiler_id: str):
    return await eliminar_alquiler_controller(alquiler_id)
