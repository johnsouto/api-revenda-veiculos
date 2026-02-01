from fastapi import APIRouter
from app.schemas.vehicle_schema import VehicleCreate, VehicleResponse
from typing import List

router = APIRouter(
    prefix="/vehicles",
    tags=["Veículos"]
)

# Banco de dados temporário em memória
fake_db = []
id_counter = 1

@router.post("/", response_model=VehicleResponse)
def create_vehicle(vehicle: VehicleCreate):
    global id_counter

    # No Pydantic V2, use model_dump() em vez de dict()
    new_vehicle = vehicle.model_dump()
    new_vehicle["id"] = id_counter
    
    fake_db.append(new_vehicle)
    id_counter += 1

    return new_vehicle

@router.get("/", response_model=List[VehicleResponse])
def list_vehicles():
    return fake_db