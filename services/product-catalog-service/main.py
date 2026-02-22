from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = FastAPI(title="Product Catalog Service", version="1.0.0")

# MongoDB connection
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = "product_catalog_db"

client = AsyncIOMotorClient(MONGODB_URL)
db = client[DATABASE_NAME]
products_collection = db["products"]
categories_collection = db["categories"]

# Pydantic Models
class Product(BaseModel):
    product_id: str
    name: str
    description: str
    price: float
    category: str
    image_url: str
    availability: bool

class Category(BaseModel):
    category_id: str
    name: str
    description: Optional[str] = None

class ProductResponse(BaseModel):
    product_id: str
    name: str
    description: str
    price: float
    category: str
    image_url: str
    availability: bool

# Helper function to convert ObjectId to string
def product_helper(product) -> dict:
    return {
        "product_id": str(product["_id"]),
        "name": product["name"],
        "description": product["description"],
        "price": product["price"],
        "category": product["category"],
        "image_url": product["image_url"],
        "availability": product["availability"]
    }

# API Endpoints
@app.get("/products", response_model=List[ProductResponse])
async def get_products(category: Optional[str] = None):
    query = {}
    if category:
        query["category"] = category
    
    products = []
    async for product in products_collection.find(query):
        products.append(product_helper(product))
    
    return products

@app.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: str):
    try:
        product = await products_collection.find_one({"_id": ObjectId(product_id)})
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return product_helper(product)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid product ID")

@app.get("/categories", response_model=List[Category])
async def get_categories():
    categories = []
    async for category in categories_collection.find({}):
        categories.append({
            "category_id": str(category["_id"]),
            "name": category["name"],
            "description": category.get("description", "")
        })
    return categories

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "product-catalog-service"}

# Seed data function (can be called manually)
@app.post("/seed")
async def seed_data():
    # Seed categories
    categories_data = [
        {"name": "Fruits & Vegetables", "description": "Fresh fruits and vegetables"},
        {"name": "Dairy & Eggs", "description": "Milk, cheese, eggs and more"},
        {"name": "Beverages", "description": "Drinks and juices"},
        {"name": "Snacks", "description": "Chips, cookies and snacks"},
        {"name": "Personal Care", "description": "Health and personal care items"},
    ]
    
    for cat_data in categories_data:
        await categories_collection.update_one(
            {"name": cat_data["name"]},
            {"$set": cat_data},
            upsert=True
        )
    
    # Seed products
    products_data = [
        {
            "name": "Fresh Apples",
            "description": "Red delicious apples",
            "price": 150.0,
            "category": "Fruits & Vegetables",
            "image_url": "https://via.placeholder.com/300?text=Apples",
            "availability": True
        },
        {
            "name": "Bananas",
            "description": "Fresh yellow bananas",
            "price": 60.0,
            "category": "Fruits & Vegetables",
            "image_url": "https://via.placeholder.com/300?text=Bananas",
            "availability": True
        },
        {
            "name": "Milk 1L",
            "description": "Fresh whole milk",
            "price": 60.0,
            "category": "Dairy & Eggs",
            "image_url": "https://via.placeholder.com/300?text=Milk",
            "availability": True
        },
        {
            "name": "Eggs (Dozen)",
            "description": "Farm fresh eggs",
            "price": 80.0,
            "category": "Dairy & Eggs",
            "image_url": "https://via.placeholder.com/300?text=Eggs",
            "availability": True
        },
        {
            "name": "Coca Cola 750ml",
            "description": "Carbonated soft drink",
            "price": 45.0,
            "category": "Beverages",
            "image_url": "https://via.placeholder.com/300?text=Coke",
            "availability": True
        },
        {
            "name": "Lays Chips",
            "description": "Classic salted chips",
            "price": 20.0,
            "category": "Snacks",
            "image_url": "https://via.placeholder.com/300?text=Lays",
            "availability": True
        },
    ]
    
    for prod_data in products_data:
        await products_collection.update_one(
            {"name": prod_data["name"]},
            {"$set": prod_data},
            upsert=True
        )
    
    return {"message": "Data seeded successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
