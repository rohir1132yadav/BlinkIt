from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv
from datetime import datetime
from enum import Enum

load_dotenv()

app = FastAPI(title="Delivery and Order Status Service", version="1.0.0")

# MongoDB connection
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = "delivery_db"

client = AsyncIOMotorClient(MONGODB_URL)
db = client[DATABASE_NAME]
order_status_collection = db["order_status"]

# Order Status Enum
class OrderStatus(str, Enum):
    PLACED = "PLACED"
    PACKED = "PACKED"
    OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY"
    DELIVERED = "DELIVERED"

# Pydantic Models
class OrderStatusResponse(BaseModel):
    order_id: str
    status: str
    last_updated: datetime

class UpdateStatusRequest(BaseModel):
    status: OrderStatus

# Helper function to get order from cart-order-service
async def get_order_from_service(order_id: str):
    import httpx
    try:
        async with httpx.AsyncClient() as client:
            # In real scenario, we'd call cart-order-service
            # For now, we'll just check if order exists in our DB
            return True
    except:
        return False

# API Endpoints
@app.get("/order/{order_id}/status", response_model=OrderStatusResponse)
async def get_order_status(order_id: str):
    try:
        status_doc = await order_status_collection.find_one({"order_id": order_id})
        if not status_doc:
            # If status doesn't exist, create default PLACED status
            status_doc = {
                "order_id": order_id,
                "status": "PLACED",
                "last_updated": datetime.utcnow()
            }
            await order_status_collection.insert_one(status_doc)
        
        return {
            "order_id": status_doc["order_id"],
            "status": status_doc["status"],
            "last_updated": status_doc["last_updated"]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid order ID: {str(e)}")

@app.post("/order/{order_id}/update-status", response_model=OrderStatusResponse)
async def update_order_status(order_id: str, status_data: UpdateStatusRequest):
    # Verify order exists (in real scenario, call cart-order-service)
    
    # Update or create status
    status_doc = {
        "order_id": order_id,
        "status": status_data.status.value,
        "last_updated": datetime.utcnow()
    }
    
    await order_status_collection.update_one(
        {"order_id": order_id},
        {"$set": status_doc},
        upsert=True
    )
    
    return {
        "order_id": order_id,
        "status": status_data.status.value,
        "last_updated": status_doc["last_updated"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "delivery-service"}

# Background task to simulate order progression (optional)
@app.post("/order/{order_id}/simulate")
async def simulate_delivery(order_id: str):
    """
    Simulates order progression through statuses.
    This is a helper endpoint for testing.
    """
    import asyncio
    
    statuses = ["PLACED", "PACKED", "OUT_FOR_DELIVERY", "DELIVERED"]
    
    for status in statuses:
        status_doc = {
            "order_id": order_id,
            "status": status,
            "last_updated": datetime.utcnow()
        }
        await order_status_collection.update_one(
            {"order_id": order_id},
            {"$set": status_doc},
            upsert=True
        )
        await asyncio.sleep(2)  # Wait 2 seconds between status updates
    
    return {"message": "Order delivery simulated", "order_id": order_id}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
