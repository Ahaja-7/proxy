from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Item
from .schemas import ItemCreate, ItemUpdate


class ItemRepository:
    def create(self, db: Session, payload: ItemCreate) -> Item:
        item = Item(name=payload.name, description=payload.description)
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    def list(self, db: Session) -> list[Item]:
        return list(db.scalars(select(Item).order_by(Item.id)).all())

    def get_by_id(self, db: Session, item_id: int) -> Item | None:
        return db.get(Item, item_id)

    def update(self, db: Session, item: Item, payload: ItemUpdate) -> Item:
        updates = payload.model_dump(exclude_unset=True)
        for field, value in updates.items():
            setattr(item, field, value)

        db.commit()
        db.refresh(item)
        return item

    def delete(self, db: Session, item: Item) -> None:
        db.delete(item)
        db.commit()
