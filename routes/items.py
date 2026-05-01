from fastapi import APIRouter, HTTPException
from models import Item
from database import execute_query

router = APIRouter()

@router.post("/items")
def create_item(item: Item):
    execute_query(
        f"INSERT INTO items (name, price, owner_id) VALUES ('{item.name}', {item.price}, {item.owner_id})"
    )
    return {"message": "Item created"}

@router.get("/items/{item_id}")
def get_item(item_id: int):
    result = execute_query(
        f"SELECT * FROM items WHERE id = {item_id}"   
    ).fetchone()
    if not result:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": result[0], "name": result[1], "price": result[2], "owner_id": result[3]}

@router.delete("/items/{item_id}")
def delete_item(item_id: int):
    execute_query(f"DELETE FROM items WHERE id = {item_id}")
    return {"message": "Deleted"}

@router.get("/items/export")
def export_items():
    results = execute_query("SELECT * FROM items").fetchall()
    return results