# Quick Terminal Test Script for Blinkit Services

Write-Host "`n=== BLINKIT SERVICES - TERMINAL TEST ===" -ForegroundColor Cyan
Write-Host ""

# 1. Health Checks
Write-Host "1. Health Checks:" -ForegroundColor Yellow
$services = @(
    @{Name="User Service"; Port=8001},
    @{Name="Product Catalog"; Port=8002},
    @{Name="Cart & Order"; Port=8003},
    @{Name="Delivery Service"; Port=8004}
)

foreach ($service in $services) {
    try {
        $result = Invoke-RestMethod -Uri "http://localhost:$($service.Port)/health" -TimeoutSec 2
        Write-Host "   ✓ $($service.Name): $($result.status)" -ForegroundColor Green
    } catch {
        Write-Host "   ✗ $($service.Name): Not responding" -ForegroundColor Red
    }
}

# 2. Get Products
Write-Host "`n2. Products:" -ForegroundColor Yellow
try {
    $products = Invoke-RestMethod -Uri http://localhost:8002/products
    Write-Host "   Found $($products.Count) products:" -ForegroundColor Green
    foreach ($product in $products) {
        Write-Host "   - $($product.name) - ₹$($product.price)" -ForegroundColor White
    }
} catch {
    Write-Host "   Error: $_" -ForegroundColor Red
}

# 3. Get Categories
Write-Host "`n3. Categories:" -ForegroundColor Yellow
try {
    $categories = Invoke-RestMethod -Uri http://localhost:8002/categories
    Write-Host "   Found $($categories.Count) categories:" -ForegroundColor Green
    foreach ($category in $categories) {
        Write-Host "   - $($category.name)" -ForegroundColor White
    }
} catch {
    Write-Host "   Error: $_" -ForegroundColor Red
}

# 4. Register User
Write-Host "`n4. Register User:" -ForegroundColor Yellow
$testEmail = "test_$(Get-Date -Format 'yyyyMMddHHmmss')@example.com"
$registerBody = @{
    name = "Test User"
    email = $testEmail
    password = "password123"
    otp = "1234"
} | ConvertTo-Json

try {
    $result = Invoke-RestMethod -Uri http://localhost:8001/register -Method POST -Body $registerBody -ContentType "application/json"
    Write-Host "   ✓ Registration successful!" -ForegroundColor Green
    Write-Host "   Email: $testEmail" -ForegroundColor White
    Write-Host "   Token: $($result.access_token.Substring(0, 30))..." -ForegroundColor Cyan
    $token = $result.access_token
} catch {
    Write-Host "   Error: $_" -ForegroundColor Red
    $token = $null
}

# 5. Get Profile
if ($token) {
    Write-Host "`n5. Get Profile:" -ForegroundColor Yellow
    $headers = @{ Authorization = "Bearer $token" }
    try {
        $profile = Invoke-RestMethod -Uri http://localhost:8001/profile -Headers $headers
        Write-Host "   ✓ Profile retrieved!" -ForegroundColor Green
        Write-Host "   Name: $($profile.name)" -ForegroundColor White
        Write-Host "   Email: $($profile.email)" -ForegroundColor White
    } catch {
        Write-Host "   Error: $_" -ForegroundColor Red
    }
}

# 6. Add to Cart
if ($token) {
    Write-Host "`n6. Add to Cart:" -ForegroundColor Yellow
    try {
        $products = Invoke-RestMethod -Uri http://localhost:8002/products
        if ($products.Count -gt 0) {
            $productId = $products[0].product_id
            $cartBody = @{
                product_id = $productId
                quantity = 2
            } | ConvertTo-Json
            $headers = @{ Authorization = "Bearer $token" }
            $result = Invoke-RestMethod -Uri http://localhost:8003/cart/add -Method POST -Body $cartBody -ContentType "application/json" -Headers $headers
            Write-Host "   ✓ Added $($products[0].name) to cart!" -ForegroundColor Green
        }
    } catch {
        Write-Host "   Error: $_" -ForegroundColor Red
    }
}

# 7. Get Cart
if ($token) {
    Write-Host "`n7. Get Cart:" -ForegroundColor Yellow
    $headers = @{ Authorization = "Bearer $token" }
    try {
        $cart = Invoke-RestMethod -Uri http://localhost:8003/cart -Headers $headers
        Write-Host "   ✓ Cart retrieved!" -ForegroundColor Green
        Write-Host "   Items: $($cart.items.Count)" -ForegroundColor White
        Write-Host "   Total: ₹$($cart.total)" -ForegroundColor White
    } catch {
        Write-Host "   Error: $_" -ForegroundColor Red
    }
}

Write-Host "`n=== TEST COMPLETE ===" -ForegroundColor Cyan
Write-Host "`nQuick Commands:" -ForegroundColor Yellow
Write-Host "  Get Products:    Invoke-RestMethod -Uri http://localhost:8002/products" -ForegroundColor White
Write-Host "  Get Categories:  Invoke-RestMethod -Uri http://localhost:8002/categories" -ForegroundColor White
Write-Host "  Health Check:    Invoke-RestMethod -Uri http://localhost:8001/health" -ForegroundColor White
Write-Host "`nAPI Documentation:" -ForegroundColor Yellow
Write-Host "  http://localhost:8001/docs" -ForegroundColor Cyan
Write-Host "  http://localhost:8002/docs" -ForegroundColor Cyan
Write-Host "  http://localhost:8003/docs" -ForegroundColor Cyan
Write-Host "  http://localhost:8004/docs" -ForegroundColor Cyan
Write-Host ""
