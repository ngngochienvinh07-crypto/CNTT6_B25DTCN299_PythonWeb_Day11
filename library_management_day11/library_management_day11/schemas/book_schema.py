from pydantic import BaseModel, ConfigDict
from typing import Optional

class BookCreateSchema(BaseModel):
    title: str
    author: str
    category: str
    price: float
    borrow_count: int = 0
    available_quantity: int = 0

class BookUpdateSchema(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    borrow_count: Optional[int] = None
    available_quantity: Optional[int] = None

class BookResponseSchema(BaseModel):
    id: int
    title: str
    author: str
    category: str
    price: float
    borrow_count: int
    available_quantity: int

    model_config = ConfigDict(from_attributes=True)
