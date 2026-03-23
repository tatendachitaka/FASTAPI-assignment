from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

items = []

class Item(BaseModel):
    name: str
    quantity: int
    published: bool = True 

@app.get("/")
def root():
    return {"Message": f"{items}"}

@app.post("/additem")
def create_item(item: Item):
    items.append(item)
    return {"Message": "Item created"}

