from fastapi import APIRouter
from app.schemas.vehicle_schema import VehicleCreate, VehicleResponse

router = APIRouter(
    prefix="/vehicles",
    tags=["Veículos"]
)

fake_db = []
vehicle_id = 1

@router.post("/", response_model=VehicleResponse)
def create_vehicle(vehicle: VehicleCreate):
    global vehicle_id

    new_vehicle = {
        "id": vehicle_id,
        **vehicle.dict()
    }
    fake_db.append(new_vehicle)
    vehicle_id += 1

    return new_vehicle

@router.get("/", response_model=list[VehicleResponse])
def list_vehicles():
    return fake_db
