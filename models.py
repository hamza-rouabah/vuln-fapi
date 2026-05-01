from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    id: Optional[int] = None
    username: str
    password: str          
    email: str
    is_admin: bool = False

class Item(BaseModel):
    id: Optional[int] = None
    name: str
    price: float
    owner_id: int