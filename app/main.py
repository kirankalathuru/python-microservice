from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI(title="items-service")


class ItemCreate(BaseModel):
    name: str
    description: str | None = None
    price: float


class Item(ItemCreate):
    id: int


_db: Dict[int, Item] = {}
_next_id = 1


@app.get("/")
def root():
    return {"service": "items", "status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/items", response_model=Item, status_code=201)
def create_item(i: ItemCreate):
    global _next_id
    item = Item(id=_next_id, **i.dict())
    _db[_next_id] = item
    _next_id += 1
    return item


@app.get("/items", response_model=List[Item])
def list_items():
    return list(_db.values())


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    item = _db.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="item not found")
    return item


@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, i: ItemCreate):
    existing = _db.get(item_id)
    if not existing:
        raise HTTPException(status_code=404, detail="item not found")
    updated = Item(id=item_id, **i.dict())
    _db[item_id] = updated
    return updated


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id in _db:
        del _db[item_id]
        return
    raise HTTPException(status_code=404, detail="item not found")
