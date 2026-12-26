import 'package:material_ui/material_ui.dart';

import 'data.dart';
import 'main.dart';
import 'store.dart';

class ProductScreen extends StatefulWidget {
  const ProductScreen(this.product, {super.key});
  final Product product;
  @override
  State<ProductScreen> createState() => _ProductScreenState();
}

class _ProductScreenState extends State<ProductScreen> {
  late Variant variant = widget.product.variants.first;

  void addToCart() {
    StoreScope.of(context).add(widget.product, variant);
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(
        content: Text('${widget.product.name} added to cart'),
        behavior: SnackBarBehavior.floating,
        duration: const Duration(seconds: 2),
      ));
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.product;
    final count = StoreScope.of(context).count;
    return Scaffold(
      appBar: AppBar(
        backgroundColor: cream,
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 20),
            child: Badge(
              isLabelVisible: count > 0,
              label: Text('$count'),
              child: const Icon(Icons.shopping_bag_outlined),
            ),
          ),
        ],
      ),
      body: ListView(padding: const EdgeInsets.fromLTRB(16, 0, 16, 16), children: [
        Hero(
          tag: p.id,
          child: ClipRRect(
            borderRadius: BorderRadius.circular(24),
            child: AnimatedSwitcher(
              duration: const Duration(milliseconds: 300),
              child: Image.asset(
                'assets/img/${variant.image}.jpg',
                key: ValueKey(variant.image),
                height: 340,
                width: double.infinity,
                fit: BoxFit.cover,
              ),
            ),
          ),
        ),
        const SizedBox(height: 18),
        Text(p.name, style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w700)),
        const SizedBox(height: 8),
        Row(children: [
          Text(rupees(p.price),
              style: const TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: green)),
          if (p.mrp != null) ...[
            const SizedBox(width: 10),
            Text(rupees(p.mrp!),
                style: const TextStyle(
                    color: Colors.black54, decoration: TextDecoration.lineThrough)),
            const SizedBox(width: 10),
            Text('${p.off}% off',
                style: const TextStyle(color: Colors.deepOrange, fontWeight: FontWeight.w600)),
          ],
          const Spacer(),
          const Icon(Icons.star, size: 18, color: Colors.amber),
          Text(' ${p.rating}', style: const TextStyle(fontWeight: FontWeight.w600)),
        ]),
        const SizedBox(height: 14),
        Text(p.about, style: const TextStyle(height: 1.5, color: Colors.black87)),
        const SizedBox(height: 18),
        Text('Colour: ${variant.name}', style: const TextStyle(fontWeight: FontWeight.w600)),
        const SizedBox(height: 10),
        Row(children: [
          for (final v in p.variants)
            Padding(
              padding: const EdgeInsets.only(right: 12),
              child: Semantics(
                button: true,
                label: v.name,
                child: GestureDetector(
                  onTap: () => setState(() => variant = v),
                  child: Container(
                    width: 44,
                    height: 44,
                    decoration: BoxDecoration(
                      color: Color(v.color),
                      shape: BoxShape.circle,
                      border: Border.all(
                          color: v == variant ? green : Colors.white, width: 4),
                    ),
                  ),
                ),
              ),
            ),
        ]),
      ]),
      bottomNavigationBar: SafeArea(
        minimum: const EdgeInsets.all(16),
        child: FilledButton(onPressed: addToCart, child: const Text('Add to cart')),
      ),
    );
  }
}
