import 'package:material_ui/material_ui.dart';

import 'cart_screen.dart';
import 'data.dart';
import 'main.dart';
import 'store.dart';

class CheckoutScreen extends StatefulWidget {
  const CheckoutScreen({super.key});
  @override
  State<CheckoutScreen> createState() => _CheckoutScreenState();
}

class _CheckoutScreenState extends State<CheckoutScreen> {
  final form = GlobalKey<FormState>();
  final name = TextEditingController();
  final address = TextEditingController();
  final pin = TextEditingController();
  String method = 'UPI';
  bool paying = false;
  Order? done;

  @override
  void dispose() {
    name.dispose();
    address.dispose();
    pin.dispose();
    super.dispose();
  }

  Future<void> pay() async {
    if (!form.currentState!.validate()) return;
    final store = StoreScope.of(context);
    setState(() => paying = true);
    // Demo payment. Put your payment gateway call here.
    await Future<void>.delayed(const Duration(seconds: 2));
    if (!mounted) return;
    final order = store.placeOrder('${name.text}, ${address.text}, ${pin.text}');
    setState(() => done = order);
  }

  Widget field(TextEditingController c, String label, String? Function(String) check,
      {TextInputType? type}) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 14),
      child: TextFormField(
        controller: c,
        keyboardType: type,
        autovalidateMode: AutovalidateMode.onUserInteraction,
        validator: (v) => check((v ?? '').trim()),
        decoration: InputDecoration(
          labelText: label,
          filled: true,
          fillColor: Colors.white,
          border: OutlineInputBorder(borderRadius: BorderRadius.circular(14)),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final order = done;
    if (order != null) return _Success(order);
    final store = StoreScope.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Checkout'), backgroundColor: cream),
      body: Form(
        key: form,
        child: ListView(padding: const EdgeInsets.all(16), children: [
          field(name, 'Full name', (v) => v.length < 2 ? 'Enter your name' : null),
          field(address, 'Address', (v) => v.length < 5 ? 'Enter your address' : null),
          field(pin, 'PIN code',
              (v) => RegExp(r'^[1-9]\d{5}$').hasMatch(v) ? null : 'Enter a 6-digit PIN code',
              type: TextInputType.number),
          const Text('Pay with', style: TextStyle(fontWeight: FontWeight.w700)),
          const SizedBox(height: 10),
          SegmentedButton<String>(
            segments: const [
              ButtonSegment(value: 'UPI', label: Text('UPI')),
              ButtonSegment(value: 'Card', label: Text('Card')),
              ButtonSegment(value: 'Cash', label: Text('Cash')),
            ],
            selected: {method},
            onSelectionChanged: (s) => setState(() => method = s.first),
          ),
          const SizedBox(height: 20),
          PriceRow('Items', '${store.count}'),
          PriceRow('Total', rupees(store.total), bold: true),
          const SizedBox(height: 6),
          const Text('Demo app. No real money is charged.',
              style: TextStyle(color: Colors.black54)),
        ]),
      ),
      bottomNavigationBar: SafeArea(
        minimum: const EdgeInsets.all(16),
        child: FilledButton(
          onPressed: paying ? null : pay,
          child: paying
              ? const SizedBox.square(
                  dimension: 22, child: CircularProgressIndicator(strokeWidth: 3))
              : Text('Pay ${rupees(store.total)}'),
        ),
      ),
    );
  }
}

class _Success extends StatelessWidget {
  const _Success(this.order);
  final Order order;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
            TweenAnimationBuilder<double>(
              tween: Tween(begin: 0, end: 1),
              duration: const Duration(milliseconds: 700),
              curve: Curves.elasticOut,
              builder: (_, v, child) => Transform.scale(scale: v, child: child),
              child: const Icon(Icons.check_circle, size: 110, color: green),
            ),
            const SizedBox(height: 18),
            const Text('Order placed!',
                style: TextStyle(fontSize: 26, fontWeight: FontWeight.w700)),
            const SizedBox(height: 8),
            Text('${order.id}  •  ${rupees(order.total)}',
                style: const TextStyle(fontSize: 16)),
            const SizedBox(height: 30),
            FilledButton(
                onPressed: () => Navigator.pop(context, true),
                child: const Text('Track my order')),
          ]),
        ),
      ),
    );
  }
}
