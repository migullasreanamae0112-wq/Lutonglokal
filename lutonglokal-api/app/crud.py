from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from app import models, schemas


def get_menu_item(db: Session, item_id: int) -> models.MenuItem | None:
    return db.scalar(select(models.MenuItem).where(models.MenuItem.id == item_id))


def list_menu_items(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    carinderia_id: int | None = None,
    category: str | None = None,
    is_available: bool | None = None,
    search: str | None = None,
) -> list[models.MenuItem]:
    stmt = select(models.MenuItem)
    if carinderia_id is not None:
        stmt = stmt.where(models.MenuItem.carinderia_id == carinderia_id)
    if category:
        stmt = stmt.where(models.MenuItem.category.ilike(category))
    if is_available is not None:
        stmt = stmt.where(models.MenuItem.is_available == is_available)
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(
            or_(
                models.MenuItem.name.ilike(pattern),
                models.MenuItem.description.ilike(pattern),
                models.MenuItem.vendor.ilike(pattern),
                models.MenuItem.category.ilike(pattern),
            )
        )
    return list(db.scalars(stmt.order_by(models.MenuItem.id).offset(skip).limit(limit)).all())


def create_menu_item(db: Session, data: schemas.MenuItemCreate) -> models.MenuItem:
    item = models.MenuItem(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def replace_menu_item(db: Session, item: models.MenuItem, data: schemas.MenuItemReplace) -> models.MenuItem:
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def update_menu_item(db: Session, item: models.MenuItem, data: schemas.MenuItemUpdate) -> models.MenuItem:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete_menu_item(db: Session, item: models.MenuItem) -> None:
    db.delete(item)
    db.commit()
