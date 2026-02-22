# Blinkit Flutter App

Flutter frontend for the B2C quick commerce application.

## Setup

1. Install Flutter SDK
2. Install dependencies:
```bash
flutter pub get
```

## Running

```bash
flutter run
```

## Screens

- Login Screen
- Signup Screen
- Home Screen (with categories and products)
- Product Detail Screen
- Cart Screen
- Order Confirmation Screen
- Order Tracking Screen

## Configuration

Update the base URLs in the provider files if services are running on different ports:
- `lib/providers/auth_provider.dart` - User Service (default: localhost:8001)
- `lib/providers/product_provider.dart` - Product Catalog Service (default: localhost:8002)
- `lib/providers/cart_provider.dart` - Cart Order Service (default: localhost:8003)
- `lib/screens/order_tracking_screen.dart` - Delivery Service (default: localhost:8004)

For Android emulator, use `10.0.2.2` instead of `localhost`.
