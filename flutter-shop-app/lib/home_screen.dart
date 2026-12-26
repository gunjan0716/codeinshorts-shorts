import 'package:material_ui/material_ui.dart';

import 'data.dart';
import 'main.dart';
import 'product_screen.dart';
import 'store.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});
  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  String query = '';
  String category = 'All';

  List<Product> get results => products
      .where((p) => category == 'All' || p.category == category)
      .where((p) => p.name.toLowerCase().contains(query.toLowerCase()))
      .toList();

  @override
  Widget build(BuildContext context) {
    final items = results;
    return CustomScrollView(slivers: [
      SliverPadding(
        padding: const EdgeInsets.fromLTRB(16, 12, 16, 0),
        sliver: SliverList.list(children: [
          const Text('Loomera',
              style: TextStyle(fontSize: 28, fontWeight: FontWeight.w700, color: green)),
          const SizedBox(height: 12),
          TextField(
            onChanged: (v) => setState(() => query = v.trim()),
            decoration: InputDecoration(
              hintText: 'Search mugs, lamps, vases...',
              prefixIcon: const Icon(Icons.search),
              filled: true,
              fillColor: Colors.white,
              contentPadding: EdgeInsets.zero,
              border: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(14), borderSide: BorderSide.none),
            ),
          ),
          const SizedBox(height: 14),
          if (query.isEmpty) const _Banner(),
          SizedBox(
            height: 44,
            child: ListView(scrollDirection: Axis.horizontal, children: [
              for (final c in categories)
                Padding(
                  padding: const EdgeInsets.only(right: 8),
                  child: ChoiceChip(
                    label: Text(c),
                    selected: c == category,
                    showCheckmark: false,
                    selectedColor: green,
                    backgroundColor: Colors.white,
                    labelStyle: TextStyle(
                        fontFamily: 'Inter',
                        fontWeight: FontWeight.w600,
                        color: c == category ? Colors.white : Colors.black87),
                    onSelected: (_) => setState(() => category = c),
                  ),
                ),
            ]),
          ),
          const SizedBox(height: 12),
        ]),
      ),
      if (items.isEmpty)
        const SliverFillRemaining(
          hasScrollBody: false,
          child: Center(child: Text('Nothing found. Try another word.')),
        ),
      SliverPadding(
        padding: const EdgeInsets.fromLTRB(16, 0, 16, 24),
        sliver: SliverGrid.builder(
          gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
              maxCrossAxisExtent: 240,
              mainAxisExtent: 250,
              crossAxisSpacing: 12,
              mainAxisSpacing: 12),
          itemCount: items.length,
          itemBuilder: (context, i) => ProductCard(items[i]),
        ),
      ),
    ]);
  }
}

class _Banner extends StatelessWidget {
  const _Banner();
  @override
  Widget build(BuildContext context) {
    return Container(
      height: 140,
      margin: const EdgeInsets.only(bottom: 14),
      clipBehavior: Clip.antiAlias,
      decoration: BoxDecoration(
          color: const Color(0xFFF1E4DA), borderRadius: BorderRadius.circular(20)),
      child: Row(children: [
        const Expanded(
          child: Padding(
            padding: EdgeInsets.only(left: 18),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('10% off today',
                    style: TextStyle(fontSize: 22, fontWeight: FontWeight.w700, color: green)),
                SizedBox(height: 6),
                Text('Use code FLUTTER10', style: TextStyle(fontWeight: FontWeight.w600)),
              ],
            ),
          ),
        ),
        Image.asset('assets/img/vase-terracotta.jpg', width: 140, height: 140, fit: BoxFit.cover),
      ]),
    );
  }
}

class ProductCard extends StatelessWidget {
  const ProductCard(this.p, {super.key});
  final Product p;

  @override
  Widget build(BuildContext context) {
    final store = StoreScope.of(context);
    final wished = store.wishlist.contains(p.id);
    return Material(
      color: Colors.white,
      borderRadius: BorderRadius.circular(18),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () => Navigator.push(
            context, MaterialPageRoute<void>(builder: (_) => ProductScreen(p))),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Expanded(
            child: Stack(fit: StackFit.expand, children: [
              Hero(
                  tag: p.id,
                  child: Image.asset('assets/img/${p.image}.jpg', fit: BoxFit.cover)),
              Positioned(
                right: 2,
                top: 2,
                child: IconButton(
                  tooltip: 'Wishlist',
                  onPressed: () => store.toggleWish(p),
                  icon: Icon(wished ? Icons.favorite : Icons.favorite_border,
                      color: wished ? Colors.red : Colors.black54),
                ),
              ),
              if (p.off > 0)
                Positioned(
                  left: 10,
                  top: 10,
                  child: Container(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                    decoration: BoxDecoration(
                        color: green, borderRadius: BorderRadius.circular(8)),
                    child: Text('${p.off}% off',
                        style: const TextStyle(
                            color: Colors.white, fontSize: 11, fontWeight: FontWeight.w600)),
                  ),
                ),
            ]),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 10, 12, 12),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(p.name,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: const TextStyle(fontWeight: FontWeight.w600)),
              const SizedBox(height: 6),
              Row(children: [
                Text(rupees(p.price),
                    style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700)),
                const Spacer(),
                const Icon(Icons.star, size: 16, color: Colors.amber),
                Text(' ${p.rating}'),
              ]),
            ]),
          ),
        ]),
      ),
    );
  }
}
