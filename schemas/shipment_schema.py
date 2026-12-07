from pydantic import BaseModel, Field
import datetime

class ShipmentCreate(BaseModel):
    tracking_number: str = Field(..., min_length=3)
    product_id: int
    quantity: int = Field(..., gt=0)
    destination: str
    recorded_temp: float

class ShipmentResponse(ShipmentCreate):
    id: int
    status: str
    created_at: datetime.datetime

    class Config:
        from_attributes = True
