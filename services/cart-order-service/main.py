from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv
from datetime import datetime
import jwt

load_dotenv()

app = FastAPI(title="Cart and Order Service", version="1.0.0")

# MongoDB connection
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = "cart_order_db"

client = AsyncIOMotorClient(MONGODB_URL)
db = client[DATABASE_NAME]
cart_collection = db["carts"]
orders_collection = db["orders"]

# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"

security = HTTPBearer()

# Pydantic Models
class CartItem(BaseModel):
    product_id: str
    quantity: int

class AddToCartRequest(BaseModel):
    product_id: str
    quantity: int

class RemoveFromCartRequest(BaseModel):
    product_id: str

class CartResponse(BaseModel):
    user_id: str
    items: List[dict]
    total: float

class CreateOrderRequest(BaseModel):
    delivery_address: str

class OrderItem(BaseModel):
    product_id: str
    name: str
    quantity: int
    price: float

class OrderResponse(BaseModel):
    order_id: str
    user_id: str
    items: List[OrderItem]
    total: float
    delivery_address: str
    order_reference: str
    created_at: datetime

# Helper Functions
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        return user_id
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

async def get_product_details(product_id: str):
    # Call the Product Catalog Service
    import httpx
    # Try Docker service name first, then localhost for local development
    base_urls = [
        "http://product-catalog-service:8002",
        "http://localhost:8002"
    ]
    
    for base_url in base_urls:
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{base_url}/products/{product_id}")
                if response.status_code == 200:
                    return response.json()
        except:
            continue
    return None

# API Endpoints
@app.post("/cart/add")
async def add_to_cart(item: AddToCartRequest, user_id: str = Depends(get_current_user)):
    # Get product details
    product = await get_product_details(item.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Get or create cart
    cart = await cart_collection.find_one({"user_id": user_id})
    
    if not cart:
        cart = {
            "user_id": user_id,
            "items": [],
            "updated_at": datetime.utcnow()
        }
        await cart_collection.insert_one(cart)
        cart = await cart_collection.find_one({"user_id": user_id})
    
    # Update or add item
    items = cart.get("items", [])
    item_found = False
    for cart_item in items:
        if cart_item["product_id"] == item.product_id:
            cart_item["quantity"] += item.quantity
            item_found = True
            break
    
    if not item_found:
        items.append({
            "product_id": item.product_id,
            "name": product["name"],
            "price": product["price"],
            "quantity": item.quantity
        })
    
    await cart_collection.update_one(
        {"user_id": user_id},
        {"$set": {"items": items, "updated_at": datetime.utcnow()}}
    )
    
    return {"message": "Item added to cart", "user_id": user_id}

@app.post("/cart/remove")
async def remove_from_cart(item: RemoveFromCartRequest, user_id: str = Depends(get_current_user)):
    cart = await cart_collection.find_one({"user_id": user_id})
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    items = cart.get("items", [])
    items = [i for i in items if i["product_id"] != item.product_id]
    
    await cart_collection.update_one(
        {"user_id": user_id},
        {"$set": {"items": items, "updated_at": datetime.utcnow()}}
    )
    
    return {"message": "Item removed from cart"}

@app.get("/cart", response_model=CartResponse)
async def get_cart(user_id: str = Depends(get_current_user)):
    cart = await cart_collection.find_one({"user_id": user_id})
    if not cart:
        return {
            "user_id": user_id,
            "items": [],
            "total": 0.0
        }
    
    items = cart.get("items", [])
    total = sum(item["price"] * item["quantity"] for item in items)
    
    return {
        "user_id": user_id,
        "items": items,
        "total": total
    }

@app.post("/order/create", response_model=OrderResponse)
async def create_order(order_data: CreateOrderRequest, user_id: str = Depends(get_current_user)):
    # Get cart
    cart = await cart_collection.find_one({"user_id": user_id})
    if not cart or not cart.get("items"):
        raise HTTPException(status_code=400, detail="Cart is empty")
    
    items = cart["items"]
    total = sum(item["price"] * item["quantity"] for item in items)
    
    # Generate order reference
    import random
    import string
    order_ref = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    # Create order
    order = {
        "user_id": user_id,
        "items": items,
        "total": total,
        "delivery_address": order_data.delivery_address,
        "order_reference": order_ref,
        "status": "PLACED",
        "created_at": datetime.utcnow()
    }
    
    result = await orders_collection.insert_one(order)
    order_id = str(result.inserted_id)
    
    # Clear cart
    await cart_collection.update_one(
        {"user_id": user_id},
        {"$set": {"items": [], "updated_at": datetime.utcnow()}}
    )
    
    return {
        "order_id": order_id,
        "user_id": user_id,
        "items": [OrderItem(**item) for item in items],
        "total": total,
        "delivery_address": order_data.delivery_address,
        "order_reference": order_ref,
        "created_at": order["created_at"]
    }

@app.get("/orders", response_model=List[OrderResponse])
async def get_orders(user_id: str = Depends(get_current_user)):
    orders = []
    async for order in orders_collection.find({"user_id": user_id}).sort("created_at", -1):
        orders.append({
            "order_id": str(order["_id"]),
            "user_id": order["user_id"],
            "items": [OrderItem(**item) for item in order["items"]],
            "total": order["total"],
            "delivery_address": order["delivery_address"],
            "order_reference": order["order_reference"],
            "created_at": order["created_at"]
        })
    return orders

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "cart-order-service"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
