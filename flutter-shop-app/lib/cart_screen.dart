import 'package:material_ui/material_ui.dart';

import 'checkout_screen.dart';
import 'data.dart';
import 'main.dart';
import 'store.dart';

class CartScreen extends StatefulWidget {
  const CartScreen({super.key, required this.onOrdered});
  final VoidCallback onOrdered;
  @override
  State<CartScreen> createState() => _CartScreenState();
}

class _CartScreenState extends State<CartScreen> {
  final code = TextEditingController();
  String? couponError;

  @override
  void dispose() {
    code.dispose();
    super.dispose();
  }

  void apply() {
    final ok = StoreScope.of(context).applyCoupon(code.text);
    setState(() => couponError = ok ? null : 'This code is not valid');
  }

  Future<void> checkout() async {
    final placed = await Navigator.push<bool>(
        context, MaterialPageRoute(builder: (_) => const CheckoutScreen()));
    if (placed == true) {
      code.clear();
      widget.onOrdered();
    }
  }

  @override
  Widget build(BuildContext context) {
    final store = StoreScope.of(context);
    if (store.cart.isEmpty) {
      return const Center(
        child: Column(mainAxisSize: MainAxisSize.min, children: [
          Icon(Icons.shopping_bag_outlined, size: 64, color: Colors.black26),
          SizedBox(height: 12),
          Text('Your cart is empty', style: TextStyle(fontSize: 18)),
        ]),
      );
    }
    return Column(children: [
      Expanded(
        child: ListView(padding: const EdgeInsets.all(16), children: [
          const Text('Your cart',
              style: TextStyle(fontSize: 24, fontWeight: FontWeight.w700)),
          const SizedBox(height: 14),
          for (final line in store.cart) _CartTile(line),
          const SizedBox(height: 6),
          TextField(
            controller: code,
            textCapitalization: TextCapitalization.characters,
            decoration: InputDecoration(
              labelText: 'Coupon code',
              errorText: couponError,
              helperText: store.coupon == null ? null : '10% discount applied',
              filled: true,
              fillColor: Colors.white,
              border: OutlineInputBorder(borderRadius: BorderRadius.circular(14)),
              suffixIcon: TextButton(onPressed: apply, child: const Text('Apply')),
            ),
          ),
        ]),
      ),
      Container(
        padding: const EdgeInsets.all(16),
        color: Colors.white,
        child: Column(children: [
          PriceRow('Subtotal', rupees(store.subtotal)),
          if (store.discount > 0)
            PriceRow('Discount', '- ${rupees(store.discount)}', color: Colors.green.shade700),
          PriceRow('Delivery', store.delivery == 0 ? 'Free' : rupees(store.delivery)),
          PriceRow('Total', rupees(store.total), bold: true),
          const SizedBox(height: 10),
          FilledButton(onPressed: checkout, child: const Text('Checkout')),
        ]),
      ),
    ]);
  }
}

class _CartTile extends StatelessWidget {
  const _CartTile(this.line);
  final CartLine line;

  @override
  Widget build(BuildContext context) {
    final store = StoreScope.of(context);
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(10),
      decoration:
          BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(18)),
      child: Row(children: [
        ClipRRect(
          borderRadius: BorderRadius.circular(12),
          child: Image.asset('assets/img/${line.variant.image}.jpg',
              width: 76, height: 76, fit: BoxFit.cover),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(line.product.name,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(fontWeight: FontWeight.w600)),
            Text(line.variant.name, style: const TextStyle(color: Colors.black54)),
            const SizedBox(height: 6),
            Text(rupees(line.total),
                style: const TextStyle(fontWeight: FontWeight.w700, color: green)),
          ]),
        ),
        IconButton(
            tooltip: 'Remove one',
            onPressed: () => store.change(line, -1),
            icon: const Icon(Icons.remove_circle_outline)),
        Text('${line.qty}', style: const TextStyle(fontWeight: FontWeight.w700)),
        IconButton(
            tooltip: 'Add one',
            onPressed: () => store.change(line, 1),
            icon: const Icon(Icons.add_circle_outline)),
      ]),
    );
  }
}

class PriceRow extends StatelessWidget {
  const PriceRow(this.label, this.value, {super.key, this.bold = false, this.color});
  final String label, value;
  final bool bold;
  final Color? color;

  @override
  Widget build(BuildContext context) {
    final style = TextStyle(
        fontSize: bold ? 18 : 15,
        color: color,
        fontWeight: bold ? FontWeight.w700 : FontWeight.w400);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3),
      child: Row(children: [Text(label, style: style), const Spacer(), Text(value, style: style)]),
    );
  }
}
