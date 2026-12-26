import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:loomera_shop/data.dart';
import 'package:loomera_shop/main.dart';
import 'package:loomera_shop/store.dart';

void main() {
  test('rupees uses Indian grouping', () {
    expect(rupees(649), '₹649');
    expect(rupees(12345), '₹12,345');
    expect(rupees(1234567), '₹12,34,567');
  });

  test('cart totals, coupon and order', () {
    final s = Store();
    final mug = products.first;
    s.add(mug, mug.variants[0]);
    expect(s.total, 649 + 79);
    s.add(mug, mug.variants[0]);
    s.add(mug, mug.variants[1]);
    expect(s.cart.length, 2);
    expect(s.count, 3);
    expect(s.delivery, 0);
    expect(s.applyCoupon('nope'), isFalse);
    expect(s.applyCoupon(' flutter10 '), isTrue);
    expect(s.discount, 195);
    expect(s.total, 1947 - 195);
    final o = s.placeOrder('Asha');
    expect(o.total, 1752);
    expect(o.lines.length, 2);
    expect(s.cart, isEmpty);
    expect(s.total, 0);
  });

  testWidgets('browse, add to cart, check out and track', (t) async {
    t.view.physicalSize = const Size(390, 844);
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    await t.pumpWidget(const ShopApp());
    await t.enterText(find.byType(TextField).first, 'mug');
    await t.pump();
    expect(find.text('Trail Bottle 750 ml'), findsNothing);
    await t.tap(find.text('Hana Speckled Mug'));
    await t.pumpAndSettle();
    await t.tap(find.text('Add to cart'));
    await t.pumpAndSettle(const Duration(seconds: 3));
    await t.tap(find.byTooltip('Back'));
    await t.pumpAndSettle();
    await t.tap(find.text('Cart'));
    await t.pumpAndSettle();
    await t.tap(find.text('Checkout'));
    await t.pumpAndSettle();
    await t.tap(find.text('Pay ₹728'));
    await t.pump();
    expect(find.text('Enter your name'), findsOneWidget);
    await t.enterText(find.byType(TextFormField).at(0), 'Asha');
    await t.enterText(find.byType(TextFormField).at(1), '12 Lake Road');
    await t.enterText(find.byType(TextFormField).at(2), '302001');
    await t.tap(find.text('Pay ₹728'));
    await t.pump(const Duration(seconds: 3));
    await t.pumpAndSettle();
    expect(find.text('Order placed!'), findsOneWidget);
    await t.tap(find.text('Track my order'));
    await t.pumpAndSettle();
    expect(find.text('LM1001'), findsOneWidget);
    await t.pump(const Duration(seconds: 10));
    await t.pumpWidget(const SizedBox());
  });
}
