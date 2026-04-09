from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# shops data
shops = [
    {"id": 1, "name": "Ramesh Grocery", "location": "Town Center"},
    {"id": 2, "name": "Fresh Vegetable Shop", "location": "Market Road"}
]

# users list (ADD HERE)
users = []
delivery_boys = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Amit"}
]

# orders list
orders = []


@app.get("/")
def home():
    return {"message": "LocalMart Delivery Platform"}


@app.get("/shops")
def get_shops():
    return shops


# SIGNUP API
@app.post("/signup")
def signup(username: str, password: str):

    user = {
        "username": username,
        "password": password
    }

    users.append(user)

    return {"message": "Signup successful"}


# LOGIN API
@app.post("/login")
def login(username: str, password: str):

    for user in users:
        if user["username"] == username and user["password"] == password:
            return {"message": "Login successful"}

    return {"message": "Invalid username or password"}


# ORDER API
@app.post("/order")
def place_order(shop_id: int, items: str):

    order = {
        "shop_id": shop_id,
        "items": items,
        "status": "Order Placed"
    }

    orders.append(order)

    return {"message": "Order placed successfully", "order": order}


# VIEW ORDERS
@app.get("/orders")
def get_orders():
    return orders


# UPDATE STATUS
@app.put("/update_status")
def update_status(order_index: int, status: str):

    if order_index < len(orders):
        orders[order_index]["status"] = status
        return {"message": "Status updated"}

    return {"message": "Order not found"}
@app.put("/assign_delivery")
def assign_delivery(order_index: int, delivery_id: int):

    if order_index < len(orders):

        orders[order_index]["delivery_boy"] = delivery_id
        orders[order_index]["status"] = "Out for Delivery"

        return {"message": "Delivery boy assigned"}

    return {"message": "Order not found"}