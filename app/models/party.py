from __future__ import annotations
import enum
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Boolean,
    DateTime,
    Enum,
    Index,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from . import Base


class PartyTypeEnum(str, enum.Enum):
    """Enum for party types."""
    SUPPLIER = "supplier"
    CUSTOMER = "customer"


class Party(Base):
    """
    Represents a party, which can be either a supplier or a customer.
    """
    __tablename__ = "parties"

    __table_args__ = (
        Index("ix_party_type_name", "party_type", "name"),
        Index("ix_party_type", "party_type"), # Additional index for party_type lookup
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    party_type: Mapped[PartyTypeEnum] = mapped_column(
        Enum(PartyTypeEnum), nullable=False
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    gstin: Mapped[Optional[str]] = mapped_column(String(15), nullable=True)
    pan: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    contact_person: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    email: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    address_line1: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    address_line2: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    state: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    state_code: Mapped[Optional[str]] = mapped_column(String(2), nullable=True)
    pincode: Mapped[Optional[str]] = mapped_column(String(6), nullable=True)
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
