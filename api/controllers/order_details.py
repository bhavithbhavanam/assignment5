# api/controllers/order_details.py
from sqlalchemy.orm import Session
from fastapi import Response, status
from ..models import models, schemas


def create(db: Session, order_detail):
    db_od = models.OrderDetail(
        order_id=order_detail.order_id,
        sandwich_id=order_detail.sandwich_id,
        amount=order_detail.amount
    )
    db.add(db_od)
    db.commit()
    db.refresh(db_od)
    return db_od


def read_all(db: Session):
    return db.query(models.OrderDetail).all()


def read_one(db: Session, order_detail_id):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()


def update(db: Session, order_detail_id, order_detail):
    db_od = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    update_data = order_detail.dict(exclude_unset=True)
    db_od.update(update_data, synchronize_session=False)
    db.commit()
    return db_od.first()


def delete(db: Session, order_detail_id):
    db_od = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    db_od.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
