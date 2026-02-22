# How to Use the Application in Chrome Browser

## Option 1: Access API Documentation (Swagger UI)

The FastAPI services provide interactive API documentation that you can use directly in Chrome:

### Step 1: Open API Documentation

Open these URLs in Chrome:

1. **User Service API Docs**
   ```
   http://localhost:8001/docs
   ```
   - Register users
   - Login
   - View profile

2. **Product Catalog API Docs**
   ```
   http://localhost:8002/docs
   ```
   - Browse products
   - View categories
   - Get product details

3. **Cart & Order API Docs**
   ```
   http://localhost:8003/docs
   ```
   - Add items to cart
   - Create orders
   - View order history

4. **Delivery Service API Docs**
   ```
   http://localhost:8004/docs
   ```
   - Check order status
   - Update delivery status

### Step 2: Test APIs in Swagger UI

1. Click on any endpoint (e.g., `POST /register`)
2. Click "Try it out"
3. Fill in the request body
4. Click "Execute"
5. See the response below

### Example: Register a User

1. Go to: http://localhost:8001/docs
2. Find `POST /register`
3. Click "Try it out"
4. Enter this JSON:
   ```json
   {
     "name": "John Doe",
     "email": "john@example.com",
     "password": "password123",
     "otp": "1234"
   }
   ```
5. Click "Execute"
6. Copy the `access_token` from the response

### Example: Browse Products

1. Go to: http://localhost:8002/docs
2. Find `GET /products`
3. Click "Try it out"
4. Click "Execute"
5. See all products in the response

### Example: Add to Cart

1. First, get a token from login/register
2. Go to: http://localhost:8003/docs
3. Find `POST /cart/add`
4. Click "Try it out"
5. Click "Authorize" button at the top
6. Enter: `Bearer YOUR_ACCESS_TOKEN`
7. Fill in the request body:
   ```json
   {
     "product_id": "PRODUCT_ID_FROM_PRODUCTS",
     "quantity": 2
   }
   ```
8. Click "Execute"

## Option 2: Direct API Calls in Chrome

You can also test APIs directly using Chrome's address bar or Developer Console:

### Using Chrome Address Bar

Simply type the URL:
```
http://localhost:8001/health
http://localhost:8002/products
http://localhost:8002/categories
```

### Using Chrome Developer Console

1. Press `F12` to open Developer Tools
2. Go to "Console" tab
3. Use `fetch()` to call APIs:

```javascript
// Get products
fetch('http://localhost:8002/products')
  .then(r => r.json())
  .then(data => console.log(data));

// Register user
fetch('http://localhost:8001/register', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    name: "Test User",
    email: "test@example.com",
    password: "password123",
    otp: "1234"
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

## Option 3: Run Flutter Web (If Available)

If you want to run the Flutter app as a web app in Chrome:

```powershell
cd frontend\flutter_app
flutter pub get
flutter run -d chrome
```

**Note**: You may need to update the API URLs in Flutter providers to use `localhost` instead of `10.0.2.2` for web.

## Quick Test Checklist

✅ **Check if services are running:**
- http://localhost:8001/health
- http://localhost:8002/health
- http://localhost:8003/health
- http://localhost:8004/health

✅ **Browse products:**
- http://localhost:8002/products
- http://localhost:8002/categories

✅ **View API documentation:**
- http://localhost:8001/docs
- http://localhost:8002/docs
- http://localhost:8003/docs
- http://localhost:8004/docs

## Troubleshooting

If you get "Connection refused" or "Cannot connect":
1. Make sure all 4 Python services are running
2. Check the service windows are open
3. Verify MongoDB is running on port 27017
