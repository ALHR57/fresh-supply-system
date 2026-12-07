from sqlalchemy.orm import Session
from models.shipment import ShipmentModel
from models.product import ProductModel
from schemas.shipment_schema import ShipmentCreate
from fastapi import HTTPException

class LogisticService:
    @staticmethod
    def create_shipment(db: Session, shipment_data: ShipmentCreate):
        product = db.query(ProductModel).filter(ProductModel.id == shipment_data.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="المنتج المطلوب للشحن غير موجود")
        if product.quantity < shipment_data.quantity:
            raise HTTPException(status_code=400, detail="الكمية المتوفرة في المستودع غير كافية")
        existing = db.query(ShipmentModel).filter(ShipmentModel.tracking_number == shipment_data.tracking_number).first()
        if existing:
            raise HTTPException(status_code=400, detail="رقم التتبع مستخدم مسبقاً")

        status_val = "REJECTED" if shipment_data.recorded_temp > product.max_temperature else "IN_TRANSIT"
        if status_val == "IN_TRANSIT":
            product.quantity -= shipment_data.quantity

        db_shipment = ShipmentModel(
            tracking_number=shipment_data.tracking_number,
            product_id=shipment_data.product_id,
            quantity=shipment_data.quantity,
            destination=shipment_data.destination,
            recorded_temp=shipment_data.recorded_temp,
            status=status_val
        )
        db.add(db_shipment)
        db.commit()
        db.refresh(db_shipment)
        return db_shipment

    @staticmethod
    def get_shipment_by_tracking(db: Session, tracking_number: str):
        shipment = db.query(ShipmentModel).filter(ShipmentModel.tracking_number == tracking_number).first()
        if not shipment:
            raise HTTPException(status_code=404, detail="الشحنة غير موجودة")
        return shipment
