# B2C Quick Commerce Application (Blinkit-like)

A minimal but functional B2C quick-commerce application built with microservices architecture.

## Tech Stack

- **Backend**: Python + FastAPI
- **Frontend**: Flutter
- **Architecture**: Microservices (4 services)
- **Database**: MongoDB
- **Containers**: Docker
- **Orchestration**: Kubernetes

## Architecture Overview

The application is split into 4 independent microservices:

1. **User Service** - Handles user registration, login, and profile management
2. **Product Catalog Service** - Manages product listing and categories
3. **Cart and Order Service** - Manages cart operations and order creation
4. **Delivery and Order Status Service** - Manages order delivery lifecycle

## Project Structure

```
.
├── services/
│   ├── user-service/
│   ├── product-catalog-service/
│   ├── cart-order-service/
│   └── delivery-service/
├── frontend/
│   └── flutter_app/
├── k8s/
│   └── manifests/
├── docker-compose.yml
└── README.md
```

## Services

### 1. User Service
- **Port**: 8001
- **APIs**:
  - `POST /register` - User registration
  - `POST /login` - User login
  - `GET /profile` - Get user profile

### 2. Product Catalog Service
- **Port**: 8002
- **APIs**:
  - `GET /products` - List all products
  - `GET /products/{product_id}` - Get product details
  - `GET /categories` - List all categories

### 3. Cart and Order Service
- **Port**: 8003
- **APIs**:
  - `POST /cart/add` - Add item to cart
  - `POST /cart/remove` - Remove item from cart
  - `GET /cart` - Get user's cart
  - `POST /order/create` - Create order from cart
  - `GET /orders` - Get user's orders

### 4. Delivery and Order Status Service
- **Port**: 8004
- **APIs**:
  - `GET /order/{order_id}/status` - Get order status
  - `POST /order/{order_id}/update-status` - Update order status

## Setup Instructions

### Prerequisites
- Python 3.9+
- Docker and Docker Compose
- Kubernetes (minikube or kind) - Optional
- Flutter SDK
- MongoDB (or use MongoDB in Docker)

### Quick Start with Docker Compose

1. Clone the repository
2. Start all services:
```bash
docker-compose up -d
```

3. Seed product data (optional):
```bash
# Access product catalog service
curl -X POST http://localhost:8002/seed
```

4. Access services:
- User Service: http://localhost:8001 (API docs: http://localhost:8001/docs)
- Product Catalog Service: http://localhost:8002 (API docs: http://localhost:8002/docs)
- Cart and Order Service: http://localhost:8003 (API docs: http://localhost:8003/docs)
- Delivery Service: http://localhost:8004 (API docs: http://localhost:8004/docs)

### Running Flutter App

1. Navigate to frontend directory:
```bash
cd frontend/flutter_app
```

2. Install dependencies:
```bash
flutter pub get
```

3. Update API URLs if needed:
   - For Android emulator, change `localhost` to `10.0.2.2` in provider files
   - For iOS simulator, `localhost` should work

4. Run the app:
```bash
flutter run
```

### Testing the Application

1. **Register a new user:**
   - Use OTP: `1234` (hardcoded)
   - After registration, you'll be automatically logged in

2. **Browse products:**
   - Home screen shows all products
   - Tap on a product to see details

3. **Add to cart and place order:**
   - Add products to cart
   - Go to cart screen
   - Enter delivery address
   - Place order

4. **Track order:**
   - After placing order, you can track it
   - Order status can be updated via delivery service API

### Kubernetes Deployment

1. Start minikube:
```bash
minikube start
```

2. Apply Kubernetes manifests:
```bash
kubectl apply -f k8s/manifests/
```

3. Check services:
```bash
kubectl get services
```

### Flutter App

1. Navigate to frontend directory:
```bash
cd frontend/flutter_app
```

2. Install dependencies:
```bash
flutter pub get
```

3. Run the app:
```bash
flutter run
```

## API Documentation

Each service exposes Swagger UI at `/docs` endpoint:
- User Service: http://localhost:8001/docs
- Product Catalog Service: http://localhost:8002/docs
- Cart and Order Service: http://localhost:8003/docs
- Delivery Service: http://localhost:8004/docs

## Environment Variables

Each service has its own `.env` file. See individual service READMEs for details.

## Assumptions

- OTP is hardcoded to `1234` for simplicity
- No payment gateway integration
- Orders are assumed prepaid once created
- Internal microservice communication is trusted (no auth between services)
- Frontend-facing APIs require JWT authentication

## Known Limitations

- No production-grade security
- No real payment integration
- No SMS/email OTP service
- Basic error handling
- No advanced filtering or pagination

## Development Tools Used

- **Backend**: FastAPI, Python
- **Frontend**: Flutter
- **Containerization**: Docker
- **Orchestration**: Kubernetes
- **AI Tools**: Cursor (for code generation and assistance)

## Transparency Requirement

### AI/Vibe Coding Tools Used
- **Cursor** - AI-assisted code generation and development

### Parts AI-Assisted
- Initial project structure setup and scaffolding
- FastAPI boilerplate code generation
- Flutter widget and screen structure generation
- Docker and Kubernetes configuration templates
- Documentation generation and formatting

### Parts Implemented/Customized Manually
- Business logic implementation (user registration, cart operations, order management)
- API endpoint logic and data validation
- Database schema design and MongoDB integration
- Service-to-service communication logic
- Error handling and exception management
- State management in Flutter (Provider pattern)
- Authentication and JWT token handling
- Testing, validation, and debugging
- Code optimization and refactoring

## Project Structure Details

```
.
├── services/
│   ├── user-service/          # User registration, login, profile
│   │   ├── main.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── README.md
│   ├── product-catalog-service/  # Products and categories
│   │   ├── main.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── README.md
│   ├── cart-order-service/    # Cart and order management
│   │   ├── main.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── README.md
│   └── delivery-service/     # Order status tracking
│       ├── main.py
│       ├── requirements.txt
│       ├── Dockerfile
│       └── README.md
├── frontend/
│   └── flutter_app/           # Flutter mobile app
│       ├── lib/
│       │   ├── main.dart
│       │   ├── providers/     # State management
│       │   └── screens/       # UI screens
│       └── pubspec.yaml
├── k8s/
│   └── manifests/             # Kubernetes deployment files
├── docker-compose.yml          # Local development setup
└── README.md
```

## API Endpoints Summary

### User Service (Port 8001)
- `POST /register` - Register new user (OTP: 1234)
- `POST /login` - User login
- `GET /profile` - Get user profile (requires auth)
- `GET /health` - Health check

### Product Catalog Service (Port 8002)
- `GET /products` - List all products (optional: ?category=name)
- `GET /products/{product_id}` - Get product details
- `GET /categories` - List all categories
- `POST /seed` - Seed sample data
- `GET /health` - Health check

### Cart and Order Service (Port 8003)
- `POST /cart/add` - Add item to cart (requires auth)
- `POST /cart/remove` - Remove item from cart (requires auth)
- `GET /cart` - Get user's cart (requires auth)
- `POST /order/create` - Create order (requires auth)
- `GET /orders` - Get user's orders (requires auth)
- `GET /health` - Health check

### Delivery Service (Port 8004)
- `GET /order/{order_id}/status` - Get order status
- `POST /order/{order_id}/update-status` - Update order status
- `POST /order/{order_id}/simulate` - Simulate delivery (testing)
- `GET /health` - Health check

## License

This is an intern assignment project.
