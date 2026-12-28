from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.database import get_db
from app.security import get_current_user, require_roles

router = APIRouter(prefix="/api/v1/menu-items", tags=["Menu Items"])


@router.post("", response_model=schemas.MenuItemResponse, status_code=status.HTTP_201_CREATED)
def create_menu_item(
    data: schemas.MenuItemCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("vendor_admin", "system_admin")),
):
    return crud.create_menu_item(db, data)


@router.get("", response_model=list[schemas.MenuItemResponse])
def get_menu_items(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    carinderia_id: int | None = Query(default=None),
    category: str | None = Query(default=None),
    is_available: bool | None = Query(default=None),
    search: str | None = Query(default=None, min_length=1),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return crud.list_menu_items(
        db=db,
        skip=skip,
        limit=limit,
        carinderia_id=carinderia_id,
        category=category,
        is_available=is_available,
        search=search,
    )


@router.get("/{item_id}", response_model=schemas.MenuItemResponse)
def get_menu_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    item = crud.get_menu_item(db, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found.")
    return item


@router.put("/{item_id}", response_model=schemas.MenuItemResponse)
def replace_menu_item(
    item_id: int,
    data: schemas.MenuItemReplace,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("vendor_admin", "system_admin")),
):
    item = crud.get_menu_item(db, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found.")
    return crud.replace_menu_item(db, item, data)


@router.patch("/{item_id}", response_model=schemas.MenuItemResponse)
def update_menu_item(
    item_id: int,
    data: schemas.MenuItemUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("vendor_admin", "system_admin")),
):
    item = crud.get_menu_item(db, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found.")
    return crud.update_menu_item(db, item, data)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_menu_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("vendor_admin", "system_admin")),
):
    item = crud.get_menu_item(db, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Menu item not found.")
    crud.delete_menu_item(db, item)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
