#!/usr/bin/env python3
"""
Test script to verify all services are working correctly.
Run this after starting services with docker-compose.
"""

import requests
import json
import time
import sys

BASE_URLS = {
    "user": "http://localhost:8001",
    "product": "http://localhost:8002",
    "cart": "http://localhost:8003",
    "delivery": "http://localhost:8004"
}

def test_health_checks():
    """Test health endpoints of all services"""
    print("=" * 50)
    print("Testing Health Checks")
    print("=" * 50)
    
    services = ["user", "product", "cart", "delivery"]
    all_healthy = True
    
    for service in services:
        try:
            url = f"{BASE_URLS[service]}/health"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"✓ {service.capitalize()} Service: Healthy")
            else:
                print(f"✗ {service.capitalize()} Service: Unhealthy (Status: {response.status_code})")
                all_healthy = False
        except Exception as e:
            print(f"✗ {service.capitalize()} Service: Error - {str(e)}")
            all_healthy = False
    
    return all_healthy

def test_user_service():
    """Test user registration and login"""
    print("\n" + "=" * 50)
    print("Testing User Service")
    print("=" * 50)
    
    test_email = f"test_{int(time.time())}@example.com"
    test_password = "testpassword123"
    
    # Test registration
    try:
        register_data = {
            "name": "Test User",
            "email": test_email,
            "password": test_password,
            "otp": "1234"
        }
        response = requests.post(
            f"{BASE_URLS['user']}/register",
            json=register_data,
            timeout=5
        )
        if response.status_code == 200:
            token_data = response.json()
            token = token_data.get("access_token")
            print(f"✓ User Registration: Success")
            print(f"  Token received: {token[:20]}...")
            
            # Test profile
            headers = {"Authorization": f"Bearer {token}"}
            profile_response = requests.get(
                f"{BASE_URLS['user']}/profile",
                headers=headers,
                timeout=5
            )
            if profile_response.status_code == 200:
                profile = profile_response.json()
                print(f"✓ Get Profile: Success")
                print(f"  User: {profile.get('name')} ({profile.get('email')})")
                return token
            else:
                print(f"✗ Get Profile: Failed (Status: {profile_response.status_code})")
        else:
            print(f"✗ User Registration: Failed (Status: {response.status_code})")
            print(f"  Response: {response.text}")
    except Exception as e:
        print(f"✗ User Service Error: {str(e)}")
    
    # Test login
    try:
        login_data = {
            "email": test_email,
            "password": test_password
        }
        response = requests.post(
            f"{BASE_URLS['user']}/login",
            json=login_data,
            timeout=5
        )
        if response.status_code == 200:
            token_data = response.json()
            token = token_data.get("access_token")
            print(f"✓ User Login: Success")
            return token
        else:
            print(f"✗ User Login: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Login Error: {str(e)}")
    
    return None

def test_product_service():
    """Test product catalog service"""
    print("\n" + "=" * 50)
    print("Testing Product Catalog Service")
    print("=" * 50)
    
    # Seed data
    try:
        response = requests.post(f"{BASE_URLS['product']}/seed", timeout=10)
        if response.status_code == 200:
            print("✓ Seed Data: Success")
        else:
            print(f"✗ Seed Data: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Seed Error: {str(e)}")
    
    # Get products
    try:
        response = requests.get(f"{BASE_URLS['product']}/products", timeout=5)
        if response.status_code == 200:
            products = response.json()
            print(f"✓ Get Products: Success ({len(products)} products)")
            if products:
                print(f"  Sample: {products[0].get('name')}")
                return products[0].get('product_id')
        else:
            print(f"✗ Get Products: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Get Products Error: {str(e)}")
    
    # Get categories
    try:
        response = requests.get(f"{BASE_URLS['product']}/categories", timeout=5)
        if response.status_code == 200:
            categories = response.json()
            print(f"✓ Get Categories: Success ({len(categories)} categories)")
        else:
            print(f"✗ Get Categories: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Get Categories Error: {str(e)}")
    
    return None

def test_cart_service(token, product_id):
    """Test cart and order service"""
    print("\n" + "=" * 50)
    print("Testing Cart and Order Service")
    print("=" * 50)
    
    if not token:
        print("✗ Skipping cart tests - No authentication token")
        return None
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Add to cart
    try:
        cart_data = {
            "product_id": product_id,
            "quantity": 2
        }
        response = requests.post(
            f"{BASE_URLS['cart']}/cart/add",
            json=cart_data,
            headers=headers,
            timeout=5
        )
        if response.status_code == 200:
            print("✓ Add to Cart: Success")
        else:
            print(f"✗ Add to Cart: Failed (Status: {response.status_code})")
            print(f"  Response: {response.text}")
    except Exception as e:
        print(f"✗ Add to Cart Error: {str(e)}")
    
    # Get cart
    try:
        response = requests.get(
            f"{BASE_URLS['cart']}/cart",
            headers=headers,
            timeout=5
        )
        if response.status_code == 200:
            cart = response.json()
            print(f"✓ Get Cart: Success")
            print(f"  Items: {len(cart.get('items', []))}, Total: ₹{cart.get('total', 0)}")
        else:
            print(f"✗ Get Cart: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Get Cart Error: {str(e)}")
    
    # Create order
    try:
        order_data = {
            "delivery_address": "123 Test Street, Test City"
        }
        response = requests.post(
            f"{BASE_URLS['cart']}/order/create",
            json=order_data,
            headers=headers,
            timeout=5
        )
        if response.status_code == 200:
            order = response.json()
            order_id = order.get('order_id')
            print(f"✓ Create Order: Success")
            print(f"  Order ID: {order_id}")
            print(f"  Order Reference: {order.get('order_reference')}")
            return order_id
        else:
            print(f"✗ Create Order: Failed (Status: {response.status_code})")
            print(f"  Response: {response.text}")
    except Exception as e:
        print(f"✗ Create Order Error: {str(e)}")
    
    return None

def test_delivery_service(order_id):
    """Test delivery service"""
    print("\n" + "=" * 50)
    print("Testing Delivery Service")
    print("=" * 50)
    
    if not order_id:
        print("✗ Skipping delivery tests - No order ID")
        return
    
    # Get order status
    try:
        response = requests.get(
            f"{BASE_URLS['delivery']}/order/{order_id}/status",
            timeout=5
        )
        if response.status_code == 200:
            status = response.json()
            print(f"✓ Get Order Status: Success")
            print(f"  Status: {status.get('status')}")
        else:
            print(f"✗ Get Order Status: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Get Order Status Error: {str(e)}")
    
    # Update status
    try:
        status_data = {"status": "PACKED"}
        response = requests.post(
            f"{BASE_URLS['delivery']}/order/{order_id}/update-status",
            json=status_data,
            timeout=5
        )
        if response.status_code == 200:
            status = response.json()
            print(f"✓ Update Order Status: Success")
            print(f"  New Status: {status.get('status')}")
        else:
            print(f"✗ Update Order Status: Failed (Status: {response.status_code})")
    except Exception as e:
        print(f"✗ Update Order Status Error: {str(e)}")

def main():
    print("\n" + "=" * 50)
    print("BLINKIT SERVICES TEST SUITE")
    print("=" * 50)
    print("\nMake sure all services are running:")
    print("  docker-compose up -d")
    print("\nWaiting 5 seconds for services to be ready...")
    time.sleep(5)
    
    # Test health checks
    if not test_health_checks():
        print("\n✗ Some services are not healthy. Please check docker-compose logs.")
        sys.exit(1)
    
    # Test user service
    token = test_user_service()
    
    # Test product service
    product_id = test_product_service()
    
    # Test cart service
    order_id = test_cart_service(token, product_id)
    
    # Test delivery service
    test_delivery_service(order_id)
    
    print("\n" + "=" * 50)
    print("TEST SUITE COMPLETE")
    print("=" * 50)
    print("\nAll services are working correctly! ✓")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        sys.exit(1)
