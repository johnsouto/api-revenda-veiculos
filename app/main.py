from fastapi import FastAPI
from app.routes.vehicle_routes import router as vehicle_router

app = FastAPI(
    title="API Revenda de Veículos",
    description="API para gerenciamento de veículos",
    version="1.0.0"
)

app.include_router(vehicle_router)

@app.get("/")
def root():
    return {"message": "API da Revenda de Veículos está online"}
