from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.item import Item
from app.schemas.item import ItemCreate


def create_item(db: Session, data: ItemCreate) -> Item:
    # Check if item with this code already exists
    existing_item = db.query(Item).filter(Item.code == data.code).first()
    if existing_item:
        raise ValueError("Item code already exists")
    
    # Create Item from data
    item_data = data.model_dump()
    item = Item(**item_data)
    
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def get_item(db: Session, item_id: int) -> Item | None:
    return db.query(Item).filter(Item.id == item_id).first()


def get_item_by_code(db: Session, code: str) -> Item | None:
    return db.query(Item).filter(Item.code == code).first()


def list_items(db: Session, *, search: str | None = None, category: str | None = None,
               is_active: bool | None = True, limit: int = 100, offset: int = 0) -> List[Item]:
    query = db.query(Item)
    
    # Apply filters
    if search:
        query = query.filter(
            (Item.code.ilike(f"%{search}%")) | 
            (Item.name.ilike(f"%{search}%"))
        )
    
    if category:
        query = query.filter(Item.category == category)
        
    if is_active is not None:
        query = query.filter(Item.is_active == is_active)
    
    # Order and limit results
    return query.order_by(Item.code.asc()).offset(offset).limit(limit).all()


def update_item(db: Session, item_id: int, data: ItemCreate) -> Item:
    item = get_item(db, item_id)
    if not item:
        raise ValueError("Item not found")
    
    # Update all fields from data
    update_data = data.model_dump()
    for key, value in update_data.items():
        setattr(item, key, value)
    
    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item_id: int) -> None:
    item = get_item(db, item_id)
    if item:
        # Soft delete: set is_active = False
        item.is_active = False
        db.commit()
