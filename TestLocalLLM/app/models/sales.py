from datetime import date, datetime
from decimal import Decimal
from typing import Optional, List

from sqlalchemy import (
    String, Integer, Numeric, Text, Enum, ForeignKey, Date, Index, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class SalesOrder(Base):
    __tablename__ = "sales_orders"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    so_number: Mapped[str] = mapped_column(String(30), unique=True, index=True, nullable=False)
    customer_id: Mapped[int] = mapped_column(Integer, ForeignKey("parties.id"), nullable=False)
    warehouse_id: Mapped[int] = mapped_column(Integer, ForeignKey("warehouses.id"), nullable=False)
    order_date: Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    dispatch_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(
        Enum("draft", "approved", "partially_dispatched", "dispatched", "cancelled", name="so_status", create_type=True),
        default="draft",
        index=True,
        nullable=False
    )
    subtotal: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    cgst_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    sgst_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    igst_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    total_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())

    customer = relationship("Party")
    warehouse = relationship("Warehouse")
    lines: Mapped[List["SalesOrderLine"]] = relationship(
        "SalesOrderLine", back_populates="sales_order", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<SalesOrder(id={self.id}, so_number='{self.so_number}', status='{self.status}')>"


class SalesOrderLine(Base):
    __tablename__ = "sales_order_lines"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    sales_order_id: Mapped[int] = mapped_column(Integer, ForeignKey("sales_orders.id"), index=True, nullable=False)
    item_id: Mapped[int] = mapped_column(Integer, ForeignKey("items.id"), nullable=False)
    quantity: Mapped[Decimal] = mapped_column(Numeric(15, 3), nullable=False)
    dispatched_quantity: Mapped[Decimal] = mapped_column(Numeric(15, 3), default=0, nullable=False)
    rate: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    gst_rate: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    cgst_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    sgst_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    igst_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0, nullable=False)
    total_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)

    sales_order = relationship("SalesOrder", back_populates="lines")
    item = relationship("Item")

    def __repr__(self) -> str:
        return f"<SalesOrderLine(id={self.id}, item_id={self.item_id}, qty={self.quantity})>"
