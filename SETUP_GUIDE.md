# Setup Guide - Blinkit B2C Quick Commerce Application

## Step-by-Step Setup Instructions

### 1. Prerequisites Installation

#### Install Python 3.9+
```bash
# Check Python version
python --version

# Install Python if needed (Windows)
# Download from https://www.python.org/downloads/
```

#### Install Docker Desktop
- Download from: https://www.docker.com/products/docker-desktop
- Install and start Docker Desktop

#### Install Flutter SDK
- Download from: https://flutter.dev/docs/get-started/install
- Add Flutter to PATH
- Verify installation:
```bash
flutter doctor
```

### 2. Clone and Setup Project

```bash
# Navigate to project directory
cd blinkit

# Verify project structure
ls services/
ls frontend/
```

### 3. Start Services with Docker Compose

```bash
# Start all services (MongoDB + 4 microservices)
docker-compose up -d

# Check if all services are running
docker-compose ps

# View logs
docker-compose logs -f
```

### 4. Seed Sample Data

```bash
# Seed products and categories
curl -X POST http://localhost:8002/seed

# Verify products are seeded
curl http://localhost:8002/products
```

### 5. Test Backend APIs

#### Test User Service
```bash
# Register a user
curl -X POST http://localhost:8001/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","password":"password123","otp":"1234"}'

# Login
curl -X POST http://localhost:8001/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

#### Test Product Catalog Service
```bash
# Get all products
curl http://localhost:8002/products

# Get categories
curl http://localhost:8002/categories
```

### 6. Setup Flutter App

```bash
# Navigate to Flutter app
cd frontend/flutter_app

# Install dependencies
flutter pub get

# For Android emulator, update localhost to 10.0.2.2 in:
# - lib/providers/auth_provider.dart
# - lib/providers/product_provider.dart
# - lib/providers/cart_provider.dart
# - lib/screens/order_tracking_screen.dart

# Run the app
flutter run
```

### 7. Using the Application

1. **Register/Login:**
   - Open the app
   - Sign up with email and password
   - Use OTP: `1234`
   - Or login with existing credentials

2. **Browse Products:**
   - Home screen shows all products
   - Tap on categories to filter
   - Tap on product to see details

3. **Add to Cart:**
   - Tap "Add to Cart" on product detail screen
   - View cart from app bar icon

4. **Place Order:**
   - Go to cart
   - Enter delivery address
   - Tap "Place Order"

5. **Track Order:**
   - After placing order, tap "Track Order"
   - View order status progression

### 8. Testing Order Status Updates

```bash
# Update order status (replace ORDER_ID)
curl -X POST http://localhost:8004/order/{ORDER_ID}/update-status \
  -H "Content-Type: application/json" \
  -d '{"status":"PACKED"}'

# Get order status
curl http://localhost:8004/order/{ORDER_ID}/status

# Simulate delivery (automatically progresses through all statuses)
curl -X POST http://localhost:8004/order/{ORDER_ID}/simulate
```

## Troubleshooting

### Services not starting
```bash
# Check Docker is running
docker ps

# Check port conflicts
netstat -ano | findstr "8001 8002 8003 8004"

# Restart services
docker-compose down
docker-compose up -d
```

### MongoDB connection issues
```bash
# Check MongoDB container
docker ps | grep mongodb

# Check MongoDB logs
docker-compose logs mongodb
```

### Flutter app can't connect to backend
- For Android emulator: Use `10.0.2.2` instead of `localhost`
- For iOS simulator: `localhost` should work
- For physical device: Use your computer's IP address

### API authentication errors
- Make sure you're logged in
- Token might be expired, try logging in again
- Check JWT_SECRET matches across services

## Stopping Services

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (clears data)
docker-compose down -v
```

## Next Steps

- Review API documentation at `/docs` endpoint of each service
- Customize products and categories
- Add more features as needed
- Deploy to Kubernetes (see k8s/README.md)
