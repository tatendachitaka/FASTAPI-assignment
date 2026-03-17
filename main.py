from fastapi import FastAPI
from fastapi.params import Body

app = FastAPI()


users = []
orders = []

@app.get("/")
def root():

    return {
        "users": users,
        "orders": orders
    }

@app.post("/adduser")
def create_user(user_data: dict = Body(...)):
    users.append(user_data)
    return {"Message": f"User created, NAME: {user_data['name']}, AGE: {user_data['age']}"}

@app.post("/addorder")
def create_order(order_data: dict = Body(...)):
    orders.append(order_data)
    # Returns a confirmation message with the item name and price
    return {"Message": f"Order created, ITEM: {order_data['item']}, PRICE: {order_data['price']}"}