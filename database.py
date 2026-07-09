from motor.motor_asyncio import AsyncIOMotorClient

# URL de conexión local de MongoDB
MONGO_URL = "mongodb://localhost:27017"

client = AsyncIOMotorClient(MONGO_URL)

# Base de datos del proyecto
db = client.inventario_carpas

# Colecciones (el equivalente a tus tablas)
usuarios_collection = db.get_collection("usuarios")
carpas_collection = db.get_collection("carpas")
alquileres_collection = db.get_collection("alquileres")