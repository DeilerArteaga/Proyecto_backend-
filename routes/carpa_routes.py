from fastapi import APIRouter
from schemas.carpa_schema import CarpaCrear, CarpaActualizar
from controllers.carpa_controller import (
    listar_carpas_controller,
    obtener_carpa_controller,
    crear_carpa_controller,
    actualizar_carpa_controller,
    eliminar_carpa_controller
)

router = APIRouter(
    prefix="/api/carpas",
    tags=["Carpas"]
)

@router.get("/")
async def listar_carpas():
   
    return await listar_carpas_controller()

@router.get("/{carpa_id}")
async def obtener_carpa(carpa_id: str):  # <-- Cambiado de int a str
    return await obtener_carpa_controller(carpa_id)

@router.post("/")
async def crear_carpa(carpa: CarpaCrear):
    return await crear_carpa_controller(carpa)

@router.put("/{carpa_id}")
async def actualizar_carpa(carpa_id: str, datos: CarpaActualizar):  
    return await actualizar_carpa_controller(carpa_id, datos)

@router.delete("/{carpa_id}")
async def eliminar_carpa(carpa_id: str):  # <-- Cambiado de int a str
    return await eliminar_carpa_controller(carpa_id)