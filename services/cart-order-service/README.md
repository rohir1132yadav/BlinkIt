# Cart and Order Service

Manages cart operations and order creation.

## APIs

- `POST /cart/add` - Add item to cart (requires authentication)
- `POST /cart/remove` - Remove item from cart (requires authentication)
- `GET /cart` - Get user's cart (requires authentication)
- `POST /order/create` - Create order from cart (requires authentication)
- `GET /orders` - Get user's orders (requires authentication)
- `GET /health` - Health check

## Running Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8003
```

## Environment Variables

- `MONGODB_URL` - MongoDB connection string
- `SECRET_KEY` - JWT secret key (should match User Service)
