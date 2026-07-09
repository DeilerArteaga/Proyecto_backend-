from fastapi import HTTPException
from bson import ObjectId
from database import carpas_collection
from models.carpa_model import carpa_helper

async def listar_carpas_controller():
    carpas = []
    # Buscamos todos los documentos de la colección de forma asíncrona
    cursor = carpas_collection.find()
    async for carpa in cursor:
        carpas.append(carpa_helper(carpa))

    return {
        "mensaje": "Inventario de carpas obtenido con éxito",
        "data": carpas
    }

async def obtener_carpa_controller(carpa_id: str):
    # Validamos que el ID tenga la estructura correcta de un ObjectId de Mongo
    if not ObjectId.is_valid(carpa_id):
        return {"mensaje": "ID de carpa no válido"}

    carpa = await carpas_collection.find_one({"_id": ObjectId(carpa_id)})

    if carpa:
        return {
            "mensaje": "Carpa encontrada",
            "data": carpa_helper(carpa)
        }
    return {"mensaje": "Carpa no encontrada"}

async def crear_carpa_controller(carpa):
    # Convertimos los datos que vienen del esquema a un diccionario común
    nueva_carpa_dict = carpa.model_dump()

    # El stock actual arranca siendo igual a la cantidad total (todavía no hay nada alquilado)
    nueva_carpa_dict["stock_actual"] = nueva_carpa_dict["cantidad_total"]

    # Insertamos en la colección de MongoDB
    resultado = await carpas_collection.insert_one(nueva_carpa_dict)

    # Buscamos el objeto recién guardado para devolverlo con su ID generado
    carpa_creada = await carpas_collection.find_one({"_id": resultado.inserted_id})

    return {
        "mensaje": "Carpa agregada al inventario correctamente",
        "data": carpa_helper(carpa_creada)
    }

async def actualizar_carpa_controller(carpa_id: str, datos):
    if not ObjectId.is_valid(carpa_id):
        return {"mensaje": "ID de carpa no válido"}

    carpa_actual = await carpas_collection.find_one({"_id": ObjectId(carpa_id)})
    if not carpa_actual:
        return {"mensaje": "Carpa no encontrada"}

    datos_actualizados = datos.model_dump()

    # Si el usuario cambia la cantidad_total (ej: compró 2 carpas más), ajustamos
    # el stock_actual por la misma diferencia, sin tocar lo que ya está alquilado.
    diferencia = datos_actualizados["cantidad_total"] - carpa_actual["cantidad_total"]
    nuevo_stock_actual = carpa_actual["stock_actual"] + diferencia

    if nuevo_stock_actual < 0:
        raise HTTPException(
            status_code=400,
            detail="No se puede reducir la cantidad total por debajo de lo que ya está alquilado actualmente."
        )

    datos_actualizados["stock_actual"] = nuevo_stock_actual

    # Ejecutamos la actualización en Mongo ($set sobreescribe solo los campos provistos)
    resultado = await carpas_collection.update_one(
        {"_id": ObjectId(carpa_id)},
        {"$set": datos_actualizados}
    )

    if resultado.matched_count > 0:
        carpa_actualizada = await carpas_collection.find_one({"_id": ObjectId(carpa_id)})
        return {
            "mensaje": "Carpa actualizada correctamente",
            "data": carpa_helper(carpa_actualizada)
        }

    return {"mensaje": "Carpa no encontrada"}

async def eliminar_carpa_controller(carpa_id: str):
    if not ObjectId.is_valid(carpa_id):
        return {"mensaje": "ID de carpa no válido"}

    resultado = await carpas_collection.delete_one({"_id": ObjectId(carpa_id)})

    if resultado.deleted_count > 0:
        return {"mensaje": "Carpa eliminada del inventario correctamente"}

    return {"mensaje": "Carpa no encontrada"}
