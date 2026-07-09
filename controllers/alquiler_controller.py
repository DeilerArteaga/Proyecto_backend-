from fastapi import HTTPException
from bson import ObjectId
from database import alquileres_collection, carpas_collection
from models.alquiler_model import alquiler_helper


async def listar_alquileres_controller():
    alquileres = []
    # Los más nuevos primero
    cursor = alquileres_collection.find().sort("fecha_inicio", -1)
    async for alquiler in cursor:
        alquileres.append(alquiler_helper(alquiler))

    return {
        "mensaje": "Listado de alquileres obtenido con éxito",
        "data": alquileres
    }


async def obtener_alquiler_controller(alquiler_id: str):
    if not ObjectId.is_valid(alquiler_id):
        return {"mensaje": "ID de alquiler no válido"}

    alquiler = await alquileres_collection.find_one({"_id": ObjectId(alquiler_id)})

    if alquiler:
        return {
            "mensaje": "Alquiler encontrado",
            "data": alquiler_helper(alquiler)
        }
    return {"mensaje": "Alquiler no encontrado"}


async def crear_alquiler_controller(alquiler):
    productos_input = alquiler.productos

    if not productos_input:
        raise HTTPException(status_code=400, detail="El alquiler debe incluir al menos un producto.")

    # 1. Validamos TODO primero (que existan y que haya stock suficiente) antes de descontar nada
    carpas_involucradas = []
    for item in productos_input:
        if not ObjectId.is_valid(item.carpa_id):
            raise HTTPException(status_code=400, detail=f"ID de carpa no válido: {item.carpa_id}")

        carpa = await carpas_collection.find_one({"_id": ObjectId(item.carpa_id)})
        if not carpa:
            raise HTTPException(status_code=404, detail=f"No se encontró la carpa con id {item.carpa_id}")

        if item.cantidad <= 0:
            raise HTTPException(status_code=400, detail=f"La cantidad para '{carpa['nombre']}' debe ser mayor a 0.")

        if carpa["stock_actual"] < item.cantidad:
            raise HTTPException(
                status_code=400,
                detail=f"Stock insuficiente para '{carpa['nombre']}'. Disponibles: {carpa['stock_actual']}, solicitados: {item.cantidad}."
            )

        carpas_involucradas.append((carpa, item.cantidad))

    # 2. Ya validado todo, descontamos el stock de cada carpa
    productos_guardados = []
    for carpa, cantidad in carpas_involucradas:
        await carpas_collection.update_one(
            {"_id": carpa["_id"]},
            {"$inc": {"stock_actual": -cantidad}}
        )
        productos_guardados.append({
            "carpa_id": str(carpa["_id"]),
            "nombre": carpa["nombre"],
            "cantidad": cantidad
        })

    # 3. Creamos el alquiler
    nuevo_alquiler_dict = {
        "cliente": alquiler.cliente,
        "productos": productos_guardados,
        "fecha_inicio": alquiler.fecha_inicio.isoformat(),
        "fecha_fin": alquiler.fecha_fin.isoformat(),
        "estado": "activo"
    }

    resultado = await alquileres_collection.insert_one(nuevo_alquiler_dict)
    alquiler_creado = await alquileres_collection.find_one({"_id": resultado.inserted_id})

    return {
        "mensaje": "Alquiler creado correctamente y stock actualizado",
        "data": alquiler_helper(alquiler_creado)
    }


async def finalizar_alquiler_controller(alquiler_id: str):
    if not ObjectId.is_valid(alquiler_id):
        return {"mensaje": "ID de alquiler no válido"}

    alquiler = await alquileres_collection.find_one({"_id": ObjectId(alquiler_id)})
    if not alquiler:
        return {"mensaje": "Alquiler no encontrado"}

    if alquiler["estado"] == "finalizado":
        return {"mensaje": "Este alquiler ya estaba finalizado", "data": alquiler_helper(alquiler)}

    # Devolvemos el stock de cada producto del alquiler
    for producto in alquiler["productos"]:
        if ObjectId.is_valid(producto["carpa_id"]):
            await carpas_collection.update_one(
                {"_id": ObjectId(producto["carpa_id"])},
                {"$inc": {"stock_actual": producto["cantidad"]}}
            )

    await alquileres_collection.update_one(
        {"_id": ObjectId(alquiler_id)},
        {"$set": {"estado": "finalizado"}}
    )

    alquiler_actualizado = await alquileres_collection.find_one({"_id": ObjectId(alquiler_id)})
    return {
        "mensaje": "Alquiler finalizado y stock devuelto correctamente",
        "data": alquiler_helper(alquiler_actualizado)
    }


async def eliminar_alquiler_controller(alquiler_id: str):
    if not ObjectId.is_valid(alquiler_id):
        return {"mensaje": "ID de alquiler no válido"}

    alquiler = await alquileres_collection.find_one({"_id": ObjectId(alquiler_id)})
    if not alquiler:
        return {"mensaje": "Alquiler no encontrado"}

    # Si todavía estaba activo, devolvemos el stock antes de borrarlo
    if alquiler["estado"] == "activo":
        for producto in alquiler["productos"]:
            if ObjectId.is_valid(producto["carpa_id"]):
                await carpas_collection.update_one(
                    {"_id": ObjectId(producto["carpa_id"])},
                    {"$inc": {"stock_actual": producto["cantidad"]}}
                )

    resultado = await alquileres_collection.delete_one({"_id": ObjectId(alquiler_id)})

    if resultado.deleted_count > 0:
        return {"mensaje": "Alquiler eliminado correctamente"}

    return {"mensaje": "Alquiler no encontrado"}
