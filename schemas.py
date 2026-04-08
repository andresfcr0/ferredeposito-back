from pydantic import BaseModel
from decimal import Decimal

class ProductCreate(BaseModel):
    name: str
    category_id: int | None = None
    unit: str
    purchase_price: Decimal
    sale_price: Decimal
    stock: int = 0

class ClientCreate(BaseModel):
    name: str
    document_number: str
    phone: str
    email: str
    address: str

class ProductDelete(BaseModel):
    id: str

class Product(ProductCreate):
    id: int

class SaleItem(BaseModel):
    product_id: int
    quantity: int
    price: Decimal

class SaleCreate(BaseModel):
    client_id: int
    items: list[SaleItem]
    total: Decimal