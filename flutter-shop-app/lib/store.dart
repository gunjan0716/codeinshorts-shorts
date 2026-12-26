import 'package:flutter/widgets.dart';

import 'data.dart';

class CartLine {
  CartLine(this.product, this.variant);
  final Product product;
  final Variant variant;
  int qty = 1;
  int get total => product.price * qty;
}

class Order {
  Order(this.id, this.lines, this.total, this.address);
  final String id, address;
  final List<CartLine> lines;
  final int total;
  int step = 0;
  static const steps = ['Order placed', 'Packed', 'Out for delivery', 'Delivered'];
}

/// One small store for the whole app. No extra package needed.
class Store extends ChangeNotifier {
  final List<CartLine> cart = [];
  final Set<String> wishlist = {};
  final List<Order> orders = [];
  String? coupon;

  int get count => cart.fold(0, (sum, l) => sum + l.qty);
  int get subtotal => cart.fold(0, (sum, l) => sum + l.total);
  int get discount => coupon == null ? 0 : (subtotal * 0.10).round();
  int get delivery => subtotal == 0 || subtotal >= 999 ? 0 : 79;
  int get total => subtotal - discount + delivery;

  void add(Product p, Variant v) {
    for (final line in cart) {
      if (line.product.id == p.id && line.variant.name == v.name) {
        line.qty++;
        return notifyListeners();
      }
    }
    cart.add(CartLine(p, v));
    notifyListeners();
  }

  void change(CartLine line, int by) {
    line.qty += by;
    if (line.qty < 1) cart.remove(line);
    if (cart.isEmpty) coupon = null;
    notifyListeners();
  }

  void toggleWish(Product p) {
    if (!wishlist.remove(p.id)) wishlist.add(p.id);
    notifyListeners();
  }

  bool applyCoupon(String code) {
    final ok = code.trim().toUpperCase() == 'FLUTTER10';
    coupon = ok ? 'FLUTTER10' : null;
    notifyListeners();
    return ok;
  }

  Order placeOrder(String address) {
    final order = Order('LM${1001 + orders.length}', List.of(cart), total, address);
    orders.insert(0, order);
    cart.clear();
    coupon = null;
    notifyListeners();
    return order;
  }

  void nextStep(Order o) {
    if (o.step < Order.steps.length - 1) {
      o.step++;
      notifyListeners();
    }
  }
}

class StoreScope extends InheritedNotifier<Store> {
  const StoreScope({super.key, required Store store, required super.child})
      : super(notifier: store);

  static Store of(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<StoreScope>()!.notifier!;
}
