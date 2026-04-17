from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from .models import Item
from .repository import ItemRepository
from .schemas import ItemCreate, ItemRead, ItemUpdate


class ItemService:
    def __init__(self, repository: ItemRepository | None = None) -> None:
        self.repository = repository or ItemRepository()

    def create_item(self, db: Session, payload: ItemCreate) -> ItemRead:
        item = self.repository.create(db, payload)
        return ItemRead.model_validate(item)

    def list_items(self, db: Session) -> list[ItemRead]:
        items = self.repository.list(db)
        return [ItemRead.model_validate(item) for item in items]

    def get_item(self, db: Session, item_id: int) -> ItemRead:
        item = self.get_item_or_404(db, item_id)
        return ItemRead.model_validate(item)

    def update_item(self, db: Session, item_id: int, payload: ItemUpdate) -> ItemRead:
        item = self.get_item_or_404(db, item_id)
        item = self.repository.update(db, item, payload)
        return ItemRead.model_validate(item)

    def delete_item(self, db: Session, item_id: int) -> None:
        item = self.get_item_or_404(db, item_id)
        self.repository.delete(db, item)

    def get_item_or_404(self, db: Session, item_id: int) -> Item:
        item = self.repository.get_by_id(db, item_id)
        if item is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        return item
