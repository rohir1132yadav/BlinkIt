# Quick Start Guide

## ✅ Services Started!

All 4 microservices have been started. They are running in separate windows.

### Service Status

- **User Service**: http://localhost:8001 ✅
- **Product Catalog Service**: http://localhost:8002 ✅  
- **Cart & Order Service**: http://localhost:8003 ✅
- **Delivery Service**: http://localhost:8004 ✅

### API Documentation

Visit these URLs in your browser to see Swagger UI:
- User Service: http://localhost:8001/docs
- Product Catalog: http://localhost:8002/docs
- Cart & Order: http://localhost:8003/docs
- Delivery: http://localhost:8004/docs

### Next Steps

1. **Seed Product Data** (if not already done):
   ```powershell
   Invoke-RestMethod -Uri http://localhost:8002/seed -Method POST
   ```

2. **Test the APIs**:
   - Register a user: http://localhost:8001/docs
   - Browse products: http://localhost:8002/docs
   - Add to cart: http://localhost:8003/docs

3. **Run Flutter App**:
   ```powershell
   cd frontend\flutter_app
   flutter pub get
   flutter run
   ```

### Test User Registration

```powershell
$body = @{
    name = "Test User"
    email = "test@example.com"
    password = "password123"
    otp = "1234"
} | ConvertTo-Json

Invoke-RestMethod -Uri http://localhost:8001/register -Method POST -Body $body -ContentType "application/json"
```

### Stop Services

To stop the services, close the Python windows that were opened, or use:
```powershell
Get-Process python | Where-Object {$_.Path -like "*Python312*"} | Stop-Process
```
