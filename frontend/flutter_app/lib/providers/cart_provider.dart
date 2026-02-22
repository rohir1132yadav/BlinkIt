import 'package:flutter/foundation.dart';
import 'dart:convert';
import 'package:http/http.dart' as http;
import 'auth_provider.dart';

class CartItem {
  final String productId;
  final String name;
  final double price;
  final int quantity;

  CartItem({
    required this.productId,
    required this.name,
    required this.price,
    required this.quantity,
  });

  factory CartItem.fromJson(Map<String, dynamic> json) {
    return CartItem(
      productId: json['product_id'] ?? '',
      name: json['name'] ?? '',
      price: (json['price'] ?? 0).toDouble(),
      quantity: json['quantity'] ?? 0,
    );
  }
}

class CartProvider with ChangeNotifier {
  static const String baseUrl = 'http://localhost:8003'; // Cart Order Service

  List<CartItem> _items = [];
  double _total = 0.0;
  bool _isLoading = false;
  AuthProvider? _authProvider;

  List<CartItem> get items => _items;
  double get total => _total;
  bool get isLoading => _isLoading;
  int get itemCount => _items.fold(0, (sum, item) => sum + item.quantity);

  void setAuthProvider(AuthProvider authProvider) {
    _authProvider = authProvider;
  }

  String? get _token => _authProvider?.token;

  Future<void> fetchCart() async {
    if (_token == null) return;

    _isLoading = true;
    notifyListeners();

    try {
      final response = await http.get(
        Uri.parse('$baseUrl/cart'),
        headers: {
          'Authorization': 'Bearer $_token',
        },
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        final List<dynamic> itemsData = data['items'] ?? [];
        _items = itemsData.map((json) => CartItem.fromJson(json)).toList();
        _total = (data['total'] ?? 0).toDouble();
      }
    } catch (e) {
      // Handle error
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> addToCart(String productId, int quantity) async {
    if (_token == null) return false;

    try {
      final response = await http.post(
        Uri.parse('$baseUrl/cart/add'),
        headers: {
          'Content-Type': 'application/json',
          'Authorization': 'Bearer $_token',
        },
        body: jsonEncode({
          'product_id': productId,
          'quantity': quantity,
        }),
      );

      if (response.statusCode == 200) {
        await fetchCart();
        return true;
      }
      return false;
    } catch (e) {
      return false;
    }
  }

  Future<bool> removeFromCart(String productId) async {
    if (_token == null) return false;

    try {
      final response = await http.post(
        Uri.parse('$baseUrl/cart/remove'),
        headers: {
          'Content-Type': 'application/json',
          'Authorization': 'Bearer $_token',
        },
        body: jsonEncode({
          'product_id': productId,
        }),
      );

      if (response.statusCode == 200) {
        await fetchCart();
        return true;
      }
      return false;
    } catch (e) {
      return false;
    }
  }

  Future<Map<String, dynamic>?> createOrder(String deliveryAddress) async {
    if (_token == null) return null;

    try {
      final response = await http.post(
        Uri.parse('$baseUrl/order/create'),
        headers: {
          'Content-Type': 'application/json',
          'Authorization': 'Bearer $_token',
        },
        body: jsonEncode({
          'delivery_address': deliveryAddress,
        }),
      );

      if (response.statusCode == 200) {
        final orderData = jsonDecode(response.body);
        await fetchCart(); // Clear cart
        return orderData;
      }
      return null;
    } catch (e) {
      return null;
    }
  }
}
