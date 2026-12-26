import 'package:material_ui/material_ui.dart';

import 'cart_screen.dart';
import 'home_screen.dart';
import 'orders_screen.dart';
import 'store.dart';

const green = Color(0xFF1F4D3D);
const cream = Color(0xFFFAF7F2);

void main() => runApp(const ShopApp());

class ShopApp extends StatefulWidget {
  const ShopApp({super.key});
  @override
  State<ShopApp> createState() => _ShopAppState();
}

class _ShopAppState extends State<ShopApp> {
  final store = Store();

  @override
  void dispose() {
    store.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return StoreScope(
      store: store,
      child: MaterialApp(
        title: 'Loomera Shop',
        debugShowCheckedModeBanner: false,
        theme: ThemeData(
          fontFamily: 'Inter',
          colorScheme: ColorScheme.fromSeed(
              seedColor: green, primary: green, surface: cream),
          scaffoldBackgroundColor: cream,
          filledButtonTheme: FilledButtonThemeData(
            style: FilledButton.styleFrom(
              minimumSize: const Size.fromHeight(52),
              textStyle: const TextStyle(
                  fontFamily: 'Inter', fontSize: 16, fontWeight: FontWeight.w600),
            ),
          ),
        ),
        home: const Shell(),
      ),
    );
  }
}

class Shell extends StatefulWidget {
  const Shell({super.key});
  @override
  State<Shell> createState() => _ShellState();
}

class _ShellState extends State<Shell> {
  int tab = 0;

  @override
  Widget build(BuildContext context) {
    final count = StoreScope.of(context).count;
    return Scaffold(
      body: SafeArea(
        child: IndexedStack(index: tab, children: [
          const HomeScreen(),
          CartScreen(onOrdered: () => setState(() => tab = 2)),
          const OrdersScreen(),
        ]),
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: tab,
        onDestinationSelected: (i) => setState(() => tab = i),
        backgroundColor: Colors.white,
        destinations: [
          const NavigationDestination(icon: Icon(Icons.storefront), label: 'Shop'),
          NavigationDestination(
            icon: Badge(
              isLabelVisible: count > 0,
              label: Text('$count'),
              child: const Icon(Icons.shopping_bag_outlined),
            ),
            label: 'Cart',
          ),
          const NavigationDestination(
              icon: Icon(Icons.local_shipping_outlined), label: 'Orders'),
        ],
      ),
    );
  }
}
