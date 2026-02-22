# Running Services Without Docker

Since Docker is not installed, here's how to run the services locally:

## Prerequisites

1. **Install MongoDB** (if not already installed):
   - Download from: https://www.mongodb.com/try/download/community
   - Or use MongoDB Atlas (cloud): https://www.mongodb.com/cloud/atlas

2. **Install Python dependencies** for each service

## Step-by-Step Setup

### 1. Install MongoDB Locally (if needed)

Download and install MongoDB Community Server from the official website.

### 2. Start MongoDB

```powershell
# If MongoDB is installed as a service, it should start automatically
# Or start manually:
mongod
```

### 3. Install Dependencies for Each Service

Open 4 separate terminal windows/tabs:

#### Terminal 1 - User Service
```powershell
cd services\user-service
python -m pip install -r requirements.txt
python main.py
```

#### Terminal 2 - Product Catalog Service
```powershell
cd services\product-catalog-service
python -m pip install -r requirements.txt
python main.py
```

#### Terminal 3 - Cart Order Service
```powershell
cd services\cart-order-service
python -m pip install -r requirements.txt
python main.py
```

#### Terminal 4 - Delivery Service
```powershell
cd services\delivery-service
python -m pip install -r requirements.txt
python main.py
```

### 4. Seed Product Data

Once all services are running, open another terminal:

```powershell
curl -X POST http://localhost:8002/seed
```

Or use PowerShell:
```powershell
Invoke-RestMethod -Uri http://localhost:8002/seed -Method POST
```

### 5. Test Services

```powershell
# Test health endpoints
Invoke-RestMethod -Uri http://localhost:8001/health
Invoke-RestMethod -Uri http://localhost:8002/health
Invoke-RestMethod -Uri http://localhost:8003/health
Invoke-RestMethod -Uri http://localhost:8004/health
```

### 6. Run Flutter App

```powershell
cd frontend\flutter_app
flutter pub get
flutter run
```

## Alternative: Install Docker Desktop

For easier setup, install Docker Desktop:
1. Download from: https://www.docker.com/products/docker-desktop
2. Install and restart your computer
3. Then run: `docker compose up -d`
