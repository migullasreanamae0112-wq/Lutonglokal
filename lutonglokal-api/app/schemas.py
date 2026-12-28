from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=120)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class MenuItemBase(BaseModel):
    carinderia_id: int | None = Field(default=None, examples=[1])
    name: str = Field(min_length=2, max_length=80, examples=["Pork Menudo"])
    price: Decimal = Field(gt=0, examples=[50.00])
    cost: Decimal = Field(default=Decimal("0.00"), ge=0, examples=[30.00])
    description: str = Field(
        min_length=2,
        max_length=240,
        examples=["A classic Filipino tomato-based stew made with pork, liver, potatoes, and carrots."],
    )
    image: str = Field(min_length=1, max_length=255, examples=["assets/img/Pork Menudo.jpg"])
    vendor: str = Field(default="LutongLokal", max_length=120, examples=["Zel Bay Carinderia"])
    category: str = Field(default="Ulam", max_length=60, examples=["Ulam"])
    stock: int = Field(default=0, ge=0, examples=[12])
    is_available: bool = True


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemReplace(MenuItemBase):
    pass


class MenuItemUpdate(BaseModel):
    carinderia_id: int | None = None
    name: str | None = Field(default=None, min_length=2, max_length=80)
    price: Decimal | None = Field(default=None, gt=0)
    cost: Decimal | None = Field(default=None, ge=0)
    description: str | None = Field(default=None, min_length=2, max_length=240)
    image: str | None = Field(default=None, min_length=1, max_length=255)
    vendor: str | None = Field(default=None, max_length=120)
    category: str | None = Field(default=None, max_length=60)
    stock: int | None = Field(default=None, ge=0)
    is_available: bool | None = None


class MenuItemResponse(MenuItemBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class OrderCreate(BaseModel):
    menu_item_id: int
    quantity: int = Field(ge=1, le=50)
    fulfillment_type: str = Field(default="pickup", pattern="^(pickup|delivery)$")
    reservation_date: str | None = None
    reservation_time: str | None = None


class OrderResponse(BaseModel):
    id: int
    user_id: int
    menu_item_id: int
    quantity: int
    total_amount: Decimal
    fulfillment_type: str
    status: str
    reservation_date: str | None
    reservation_time: str | None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
