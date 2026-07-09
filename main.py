from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Importamos los routers (que ahora por dentro usarán MongoDB)
from routes.usuario_routes import router as usuario_router
from routes.carpa_routes import router as carpa_router
from routes.alquiler_routes import router as alquiler_router

app = FastAPI(
    title="API de Inventario de Carpas",
    description="Backend organizado para el control de stock, precios y edición de productos de carpas (MongoDB)",
    version="1.0.0"
)

origins = [
    "http://localhost:8100",
    "http://localhost",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def inicio():
    return {
        "mensaje": "API del negocio de Carpas funcionando correctamente con MongoDB"
    }

# Registramos las rutas en la aplicación
app.include_router(usuario_router)
app.include_router(carpa_router)
app.include_router(alquiler_router)