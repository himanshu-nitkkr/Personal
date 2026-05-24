from datetime import datetime
from decimal import Decimal
from typing import Optional, Literal
from pydantic import BaseModel, Field, field_validator
from pydantic.config import ConfigDict


class ItemBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    code: str = Field(..., max_length=50)
    name: str
    description: Optional[str] = None
    hsn_code: Optional[str] = None
    unit_of_measure: str
    gst_rate: Decimal
    category: Literal["raw_material", "wip", "finished_good"]
    reorder_point: Optional[Decimal] = None
    min_stock: Optional[Decimal] = None
    max_stock: Optional[Decimal] = None
    purchase_price: Optional[Decimal] = None
    sale_price: Optional[Decimal] = None

    @field_validator("gst_rate")
    @classmethod
    def validate_gst_rate(cls, v):
        valid_rates = {0, 5, 12, 18, 28}
        if v not in valid_rates:
            raise ValueError(f"GST rate must be one of {valid_rates}")
        return v

    @field_validator("code")
    @classmethod
    def validate_code(cls, v):
        if not v.isupper():
            raise ValueError("Code must be uppercase")
        if not v.replace("-", "").isalnum():
            raise ValueError("Code must be alphanumeric with dashes only")
        if not (2 <= len(v) <= 50):
            raise ValueError("Code must be between 2 and 50 characters")
        return v


class ItemCreate(ItemBase):
    pass


class ItemRead(ItemBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
