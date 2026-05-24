from datetime import datetime
from typing import Optional

from sqlalchemy import String, Integer, Boolean, Enum, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base
from passlib.hash import bcrypt


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(200), nullable=False)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    role: Mapped[str] = mapped_column(
        Enum("admin", "manager", "operator", name="user_role", create_type=True),
        default="operator",
        nullable=False
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    def set_password(self, plain: str) -> None:
        self.password_hash = bcrypt.hash(plain)

    def verify_password(self, plain: str) -> bool:
        return bcrypt.verify(plain, self.password_hash)

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username='{self.username}', role='{self.role}')>"
