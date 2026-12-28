from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.security import get_current_user

router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])


@router.post("", response_model=schemas.OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(
    data: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    item = db.scalar(select(models.MenuItem).where(models.MenuItem.id == data.menu_item_id))
    if not item or not item.is_available:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item unavailable.")
    if item.stock < data.quantity:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock.")

    item.stock -= data.quantity
    order = models.Order(
        user_id=current_user.id,
        menu_item_id=item.id,
        quantity=data.quantity,
        total_amount=item.price * data.quantity,
        fulfillment_type=data.fulfillment_type,
        reservation_date=data.reservation_date,
        reservation_time=data.reservation_time,
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


@router.get("/{order_id}", response_model=schemas.OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    order = db.scalar(select(models.Order).where(models.Order.id == order_id))
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found.")
    if order.user_id != current_user.id and current_user.role != "system_admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not your order.")
    return order
