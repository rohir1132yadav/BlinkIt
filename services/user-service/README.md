# User Service

Handles user registration, login, and profile management.

## APIs

- `POST /register` - Register a new user
  - Body: `{ "name": "string", "email": "string", "password": "string", "otp": "1234" }`
- `POST /login` - Login user
  - Body: `{ "email": "string", "password": "string" }`
- `GET /profile` - Get user profile (requires authentication)
- `GET /health` - Health check

## Running Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8001
```

## Environment Variables

- `MONGODB_URL` - MongoDB connection string
- `SECRET_KEY` - JWT secret key
