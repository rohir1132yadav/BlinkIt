import 'package:flutter/material.dart';
import 'dart:convert';
import 'package:http/http.dart' as http;

class OrderTrackingScreen extends StatefulWidget {
  final String? orderId;

  const OrderTrackingScreen({super.key, this.orderId});

  @override
  State<OrderTrackingScreen> createState() => _OrderTrackingScreenState();
}

class _OrderTrackingScreenState extends State<OrderTrackingScreen> {
  Map<String, dynamic>? _orderStatus;
  bool _isLoading = true;
  final String baseUrl = 'http://localhost:8004'; // Delivery Service

  @override
  void initState() {
    super.initState();
    if (widget.orderId != null) {
      _fetchOrderStatus();
    } else {
      _fetchAllOrders();
    }
  }

  Future<void> _fetchOrderStatus() async {
    setState(() => _isLoading = true);
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/order/${widget.orderId}/status'),
      );

      if (response.statusCode == 200) {
        setState(() {
          _orderStatus = jsonDecode(response.body);
          _isLoading = false;
        });
      }
    } catch (e) {
      setState(() => _isLoading = false);
    }
  }

  Future<void> _fetchAllOrders() async {
    // This would fetch from cart-order-service
    setState(() => _isLoading = false);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Order Tracking'),
        backgroundColor: Colors.green,
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : _orderStatus == null
              ? const Center(child: Text('No order found'))
              : Padding(
                  padding: const EdgeInsets.all(24.0),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Order ID: ${_orderStatus!['order_id']}',
                        style: const TextStyle(
                          fontSize: 18,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      const SizedBox(height: 24),
                      _buildStatusStep('PLACED', _orderStatus!['status']),
                      _buildStatusStep('PACKED', _orderStatus!['status']),
                      _buildStatusStep('OUT_FOR_DELIVERY', _orderStatus!['status']),
                      _buildStatusStep('DELIVERED', _orderStatus!['status']),
                      const SizedBox(height: 24),
                      Text(
                        'Last Updated: ${_orderStatus!['last_updated']}',
                        style: const TextStyle(fontSize: 14, color: Colors.grey),
                      ),
                    ],
                  ),
                ),
    );
  }

  Widget _buildStatusStep(String status, String currentStatus) {
    final statusOrder = ['PLACED', 'PACKED', 'OUT_FOR_DELIVERY', 'DELIVERED'];
    final currentIndex = statusOrder.indexOf(currentStatus);
    final stepIndex = statusOrder.indexOf(status);
    final isCompleted = stepIndex <= currentIndex;
    final isCurrent = stepIndex == currentIndex;

    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8.0),
      child: Row(
        children: [
          Container(
            width: 40,
            height: 40,
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              color: isCompleted ? Colors.green : Colors.grey[300],
            ),
            child: Icon(
              isCompleted ? Icons.check : Icons.radio_button_unchecked,
              color: isCompleted ? Colors.white : Colors.grey,
            ),
          ),
          const SizedBox(width: 16),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  status.replaceAll('_', ' '),
                  style: TextStyle(
                    fontSize: 16,
                    fontWeight: isCurrent ? FontWeight.bold : FontWeight.normal,
                    color: isCurrent ? Colors.green : Colors.black,
                  ),
                ),
                if (isCurrent)
                  const Text(
                    'Current Status',
                    style: TextStyle(fontSize: 12, color: Colors.grey),
                  ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
