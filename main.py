from fastapi import FastAPI
from fastapi.params import Body

app = FastAPI()

users = []
orders = []

@app.get("/")
def root():
    return {"users": users, "orders": orders}

@app.post("/adduser")
def create_item(tomasz: dict = Body(...)):
    users.append(tomasz)
    return {"Message": f"User created, NAME: {tomasz['name']}, AGE: {tomasz['age']}"}

@app.post("/addorder")
def create_order(order_data: dict = Body(...)):
    orders.append(order_data)
    return {"Message": f"Order created, ITEM: {order_data['item']}, PRICE: {order_data['price']}"}

@app.get("/{number}")
def get_user_by_index(number: int):
    return {"Message": f"{users[number]}"}
