from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional
from core.database import get_db
from schemas.product_schema import ProductCreate, ProductResponse
from services.inventory_service import InventoryService
from services.auth_service import AuthService

router = APIRouter()

@router.post("/products", response_model=ProductResponse)
def add_product(product: ProductCreate, operator_username: Optional[str] = None, db: Session = Depends(get_db)):
    if operator_username:
        AuthService.check_permission(db, operator_username, ["admin", "staff"])
    return InventoryService.register_product(db, product)

@router.post("/audit/{product_id}")
def audit_temperature(product_id: int, current_temp: float, inspector_username: Optional[str] = None, db: Session = Depends(get_db)):
    if inspector_username:
        AuthService.check_permission(db, inspector_username, ["admin", "inspector"])
    return InventoryService.audit_storage_conditions(db, product_id, current_temp)

@router.get("/spoilage-report")
def spoilage_report(db: Session = Depends(get_db)):
    return InventoryService.get_spoilage_report(db)
