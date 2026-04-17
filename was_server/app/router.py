from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from .dependencies import get_db
from .schemas import ItemCreate, ItemRead, ItemUpdate
from .service import ItemService


router = APIRouter()
service = ItemService()


@router.post("/items", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, db: Session = Depends(get_db)) -> ItemRead:
    return service.create_item(db, payload)


@router.get("/items", response_model=list[ItemRead])
def list_items(db: Session = Depends(get_db)) -> list[ItemRead]:
    return service.list_items(db)


@router.get("/items/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)) -> ItemRead:
    return service.get_item(db, item_id)


@router.put("/items/{item_id}", response_model=ItemRead)
def update_item(item_id: int, payload: ItemUpdate, db: Session = Depends(get_db)) -> ItemRead:
    return service.update_item(db, item_id, payload)


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)) -> Response:
    service.delete_item(db, item_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
