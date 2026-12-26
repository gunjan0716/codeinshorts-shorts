import 'dart:async';

import 'package:material_ui/material_ui.dart';

import 'data.dart';
import 'main.dart';
import 'store.dart';

class OrdersScreen extends StatelessWidget {
  const OrdersScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final orders = StoreScope.of(context).orders;
    if (orders.isEmpty) {
      return const Center(child: Text('No orders yet', style: TextStyle(fontSize: 18)));
    }
    return ListView(padding: const EdgeInsets.all(16), children: [
      const Text('Your orders', style: TextStyle(fontSize: 24, fontWeight: FontWeight.w700)),
      const SizedBox(height: 14),
      for (final o in orders) OrderCard(o, key: ValueKey(o.id)),
    ]);
  }
}

class OrderCard extends StatefulWidget {
  const OrderCard(this.order, {super.key});
  final Order order;
  @override
  State<OrderCard> createState() => _OrderCardState();
}

class _OrderCardState extends State<OrderCard> {
  late final Timer timer;

  @override
  void initState() {
    super.initState();
    // Demo tracking: one step every 3 seconds. Use a server stream in a real app.
    timer = Timer.periodic(const Duration(seconds: 3), (t) {
      StoreScope.of(context).nextStep(widget.order);
      if (widget.order.step == Order.steps.length - 1) t.cancel();
    });
  }

  @override
  void dispose() {
    timer.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final o = widget.order;
    return Container(
      margin: const EdgeInsets.only(bottom: 14),
      padding: const EdgeInsets.all(16),
      decoration:
          BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(18)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Text(o.id, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700)),
          const Spacer(),
          Text(rupees(o.total),
              style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700, color: green)),
        ]),
        const SizedBox(height: 12),
        Row(children: [
          for (final l in o.lines.take(4))
            Padding(
              padding: const EdgeInsets.only(right: 8),
              child: ClipRRect(
                borderRadius: BorderRadius.circular(10),
                child: Image.asset('assets/img/${l.variant.image}.jpg', width: 58, height: 58),
              ),
            ),
        ]),
        const SizedBox(height: 16),
        for (var i = 0; i < Order.steps.length; i++)
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 6),
            child: Row(children: [
              Icon(i <= o.step ? Icons.check_circle : Icons.radio_button_unchecked,
                  color: i <= o.step ? green : Colors.black26),
              const SizedBox(width: 12),
              Text(Order.steps[i],
                  style: TextStyle(
                      fontSize: 15,
                      color: i <= o.step ? Colors.black : Colors.black45,
                      fontWeight: i == o.step ? FontWeight.w700 : FontWeight.w400)),
            ]),
          ),
        const SizedBox(height: 8),
        Text(o.address, style: const TextStyle(color: Colors.black54)),
      ]),
    );
  }
}
