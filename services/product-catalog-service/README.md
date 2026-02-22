# Product Catalog Service

Manages product listing and categories.

## APIs

- `GET /products` - List all products (optional query param: `category`)
- `GET /products/{product_id}` - Get product details
- `GET /categories` - List all categories
- `POST /seed` - Seed sample data (for development)
- `GET /health` - Health check

## Running Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8002
```

## Environment Variables

- `MONGODB_URL` - MongoDB connection string
