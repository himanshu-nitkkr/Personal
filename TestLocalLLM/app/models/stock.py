from datetime import datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import (
    String, Integer, Numeric, Text, Enum, Index, UniqueConstraint,
    ForeignKey, CheckConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class StockBalance(Base):
    __tablename__ = "stock_balances"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    item_id: Mapped[int] = mapped_column(Integer, ForeignKey("items.id"), index=True, nullable=False)
    warehouse_id: Mapped[int] = mapped_column(Integer, ForeignKey("warehouses.id"), index=True, nullable=False)
    quantity: Mapped[Decimal] = mapped_column(Numeric(15, 3), default=0, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        UniqueConstraint("item_id", "warehouse_id", name="uix_item_warehouse"),
    )

    item = relationship("Item")
    warehouse = relationship("Warehouse")


class StockMovement(Base):
    __tablename__ = "stock_movements"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    item_id: Mapped[int] = mapped_column(Integer, ForeignKey("items.id"), index=True, nullable=False)
    warehouse_id: Mapped[int] = mapped_column(Integer, ForeignKey("warehouses.id"), index=True, nullable=False)
    movement_type: Mapped[str] = mapped_column(
        Enum(
            "purchase_receipt", "sales_dispatch", "transfer_in",
            "transfer_out", "adjustment_in", "adjustment_out",
            name="movement_type", create_type=True
        ),
        nullable=False
    )
    quantity: Mapped[Decimal] = mapped_column(Numeric(15, 3), nullable=False)
    reference_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    reference_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    reference_number: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    __table_args__ = (
        Index("ix_stock_movement_created_at", "created_at"),
        CheckConstraint("quantity > 0", name="ck_movement_quantity_positive"),
    )

    item = relationship("Item")
    warehouse = relationship("Warehouse")