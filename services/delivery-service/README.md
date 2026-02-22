# Delivery and Order Status Service

Manages order delivery lifecycle and status tracking.

## APIs

- `GET /order/{order_id}/status` - Get current order status
- `POST /order/{order_id}/update-status` - Update order status
- `POST /order/{order_id}/simulate` - Simulate order delivery (for testing)
- `GET /health` - Health check

## Order Status Flow

1. PLACED - Order has been created
2. PACKED - Order is being packed
3. OUT_FOR_DELIVERY - Order is out for delivery
4. DELIVERED - Order has been delivered

## Running Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8004
```

## Environment Variables

- `MONGODB_URL` - MongoDB connection string
