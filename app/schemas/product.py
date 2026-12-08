from pydantic import BaseModel, Field
from typing import Optional
from datetime import date
from app.models.product import ProductCategory, ProductStatus


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    category: ProductCategory
    variety: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    unit: str = Field(..., min_length=1, max_length=30)
    price_per_unit: float = Field(..., gt=0)
    quantity_available: float = Field(..., ge=0)
    harvest_date: Optional[date] = None
    is_organic: bool = False


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=150)
    category: Optional[ProductCategory] = None
    variety: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    unit: Optional[str] = Field(None, min_length=1, max_length=30)
    price_per_unit: Optional[float] = Field(None, gt=0)
    quantity_available: Optional[float] = Field(None, ge=0)
    harvest_date: Optional[date] = None
    is_organic: Optional[bool] = None
    status: Optional[ProductStatus] = None
