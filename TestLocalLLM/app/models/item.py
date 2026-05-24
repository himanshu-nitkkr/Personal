from datetime import datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import String, Integer, Boolean, Numeric, Enum, Text, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    hsn_code: Mapped[Optional[str]] = mapped_column(String(8), nullable=True)
    unit_of_measure: Mapped[str] = mapped_column(String(20), nullable=False)

    gst_rate: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    category: Mapped[str] = mapped_column(
        Enum("raw_material", "wip", "finished_good", name="item_category", create_type=True),
        index=True,
        nullable=False
    )
    reorder_point: Mapped[Optional[Decimal]] = mapped_column(Numeric(15, 3), nullable=True)
    min_stock: Mapped[Optional[Decimal]] = mapped_column(Numeric(15, 3), nullable=True)
    max_stock: Mapped[Optional[Decimal]] = mapped_column(Numeric(15, 3), nullable=True)
    purchase_price: Mapped[Optional[Decimal]] = mapped_column(Numeric(15, 2), nullable=True)
    sale_price: Mapped[Optional[Decimal]] = mapped_column(Numeric(15, 2), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("gst_rate IN (0, 5, 12, 18, 28)"),
    )

    def __repr__(self) -> str:
        return f"<Item(id={self.id}, code='{self.code}', name='{self.name}')>"