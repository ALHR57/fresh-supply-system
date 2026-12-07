from pydantic import BaseModel, Field
import datetime

class ProductCreate(BaseModel):
    sku: str = Field(..., min_length=2)
    name: str = Field(..., min_length=2)
    category: str
    quantity: int = Field(..., ge=0)
    max_temperature: float
    expiry_date: datetime.datetime

class ProductResponse(ProductCreate):
    id: int
    created_at: datetime.datetime

    class Config:
        from_attributes = True
