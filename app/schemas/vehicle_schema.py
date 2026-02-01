from pydantic import BaseModel, ConfigDict

class VehicleBase(BaseModel):
    marca: str
    modelo: str
    ano: int
    preco: float

class VehicleCreate(VehicleBase):
    pass

class VehicleResponse(VehicleBase):
    id: int

    # Correção do Warning: 'orm_mode' agora é 'from_attributes'
    model_config = ConfigDict(from_attributes=True)