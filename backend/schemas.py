from pydantic import BaseModel, Field, EmailStr, StringConstraints
from typing import Annotated

class Login(BaseModel):
    username: str 
    password: str

NonBlankStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

class Register(BaseModel):
    username: EmailStr
    password: str = Field(min_length=1, pattern=r"\S")
    name: NonBlankStr = Field(max_length=255)
    lastname: NonBlankStr = Field(max_length=255)

class CartItem(BaseModel):
    price_id: str
    quantity: int = Field(ge=1)

class PlaceOrder(BaseModel):
    cart: list[CartItem] = Field(min_length=1)
    restaurant_id: int