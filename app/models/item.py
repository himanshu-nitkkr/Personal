from __future__ import annotations
import enum
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    Enum,
    Index,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from . import Base


class ItemCategoryEnum(str, enum.Enum):
    """Enum for item categories."""
    RAW_MATERIAL = "raw_material"
    WIP = "wip"
    FINISHED_GOOD = "finished_good"


class Item(Base):
    """
    Represents an item in the inventory system.
    Can be a raw material, work-in-progress, or finished good.
    """
    __tablename__ = "items"

    __table_args__ = (
        CheckConstraint(
            "gst_rate IN (0, 5, 12, 18, 28)", name="ck_item_gst_rate"
        ),
        Index("ix_item_code", "code"),
        Index("ix_item_category", "category"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    hsn_code: Mapped[Optional[str]] = mapped_column(String(8), nullable=True)
    unit_of_measure: Mapped[str] = mapped_column(String(20), nullable=False)
    gst_rate: Mapped[float] = mapped_column(Numeric(5, 2), nullable=False)
    category: Mapped[ItemCategoryEnum] = mapped_column(
        Enum(ItemCategoryEnum), nullable=False
    )
    reorder_point: Mapped[Optional[float]] = mapped_column(Numeric(15, 3), nullable=True)
    min_stock: Mapped[Optional[float]] = mapped_column(Numeric(15, 3), nullable=True)
    max_stock: Mapped[Optional[float]] = mapped_column(Numeric(15, 3), nullable=True)
    purchase_price: Mapped[Optional[float]] = mapped_column(Numeric(15, 2), nullable=True)
    sale_price: Mapped[Optional[float]] = mapped_column(Numeric(15, 2), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return f"<Item(id={self.id}, code='{self.code}', name='{self.name}')>"
