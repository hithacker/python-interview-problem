
from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int
    category: str
    name: str
    price: str  # "$1", "$2", etc.
    stock: int = Field(ge=0)
