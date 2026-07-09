from bson import ObjectId
from database import usuarios_collection
from models.usuario_model import usuario_helper

async def listar_usuarios_controller():
    usuarios = []
    # Buscamos todos los usuarios de la colección de forma asíncrona
    cursor = usuarios_collection.find()
    async for usuario in cursor:
        usuarios.append(usuario_helper(usuario))
        
    return {
        "mensaje": "Listado de usuarios obtenido con éxito",
        "data": usuarios
    }

async def obtener_usuario_controller(usuario_id: str):
    # Validamos si el string es un ID legítimo de MongoDB
    if not ObjectId.is_valid(usuario_id):
        return {"mensaje": "ID de usuario no válido"}
        
    usuario = await usuarios_collection.find_one({"_id": ObjectId(usuario_id)})
    
    if usuario:
        return {
            "mensaje": "Usuario encontrado",
            "data": usuario_helper(usuario)
        }
        
    return {"mensaje": "Usuario no encontrado"}

async def crear_usuario_controller(usuario):
    # Convertimos los datos que vienen del esquema de Pydantic a diccionario
    nuevo_usuario_dict = usuario.model_dump()
    
    # Insertamos el documento directamente en MongoDB
    resultado = await usuarios_collection.insert_one(nuevo_usuario_dict)
    
    # Recuperamos el documento recién creado para asegurarnos de que se guardó bien
    usuario_creado = await usuarios_collection.find_one({"_id": resultado.inserted_id})
    
    return {
        "mensaje": "Usuario creado correctamente",
        "data": usuario_helper(usuario_creado)
    }

async def actualizar_usuario_controller(usuario_id: str, datos):
    if not ObjectId.is_valid(usuario_id):
        return {"mensaje": "ID de usuario no válido"}
        
    datos_actualizados = datos.model_dump()
    
    # Usamos $set para actualizar los campos provistos
    resultado = await usuarios_collection.update_one(
        {"_id": ObjectId(usuario_id)},
        {"$set": datos_actualizados}
    )
    
    if resultado.matched_count > 0:
        usuario_actualizado = await usuarios_collection.find_one({"_id": ObjectId(usuario_id)})
        return {
            "mensaje": "Usuario actualizado correctamente",
            "data": usuario_helper(usuario_actualizado)
        }
        
    return {"mensaje": "Usuario no encontrado"}

async def eliminar_usuario_controller(usuario_id: str):
    if not ObjectId.is_valid(usuario_id):
        return {"mensaje": "ID de usuario no válido"}
        
    resultado = await usuarios_collection.delete_one({"_id": ObjectId(usuario_id)})
    
    if resultado.deleted_count > 0:
        return {"mensaje": "Usuario eliminado correctamente"}
        
    return {"mensaje": "Usuario no encontrado"}