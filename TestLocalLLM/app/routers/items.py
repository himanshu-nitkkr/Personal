from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.schemas.item import ItemCreate, ItemRead
from app.services.item_service import create_item, get_item, list_items, update_item, delete_item

router = APIRouter(prefix="/api/items", tags=["items"])

def get_db():
    # TODO: Replace with actual database session dependency (e.g., from app.database import get_db)
    yield None

@router.post("/", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item_endpoint(data: ItemCreate, db: Session = Depends(get_db)):
    try:
        return create_item(db, data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/", response_model=List[ItemRead])
def list_items_endpoint(
    search: str | None = None,
    category: str | None = None,
    is_active: bool | None = True,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    return list_items(db, search=search, category=category, is_active=is_active, limit=limit, offset=offset)

@router.get("/{item_id}", response_model=ItemRead)
def get_item_endpoint(item_id: int, db: Session = Depends(get_db)):
    item = get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item

@router.put("/{item_id}", response_model=ItemRead)
def update_item_endpoint(item_id: int, data: ItemCreate, db: Session = Depends(get_db)):
    try:
        return update_item(db, item_id, data)
    except ValueError as e:
        if "not found" in str(e).lower():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
        raise

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item_endpoint(item_id: int, db: Session = Depends(get_db)):
    delete_item(db, item_id)
    return None
