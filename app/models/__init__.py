from __future__ import annotations
from sqlalchemy.orm import DeclarativeBase

# Define the shared Base class for all models
class Base(DeclarativeBase):
    pass

# Import all models to register them with Base
from .item import Item
from .party import Party
from .warehouse import Warehouse
from .stock import StockBalance, StockMovement
from .purchase import PurchaseOrder, PurchaseOrderLine
