# Loomera Shop: a complete Flutter e-commerce demo

Search, categories, wishlist, colour options, cart, coupon, checkout and order tracking.
One codebase. Only Flutter and its `material_ui` package.

This is a demo. Products are samples, payment is simulated and the data resets when you restart the app.
Coupon: `FLUTTER10`

```bash
flutter create --platforms=android,ios,web .   # adds the platform folders
flutter pub get
flutter run
```

| File | What it does |
|---|---|
| `lib/data.dart` | Products and rupee formatting |
| `lib/store.dart` | Cart, coupon, wishlist and orders |
| `lib/home_screen.dart` | Search, categories, product grid |
| `lib/product_screen.dart` | Photos, colours, add to cart |
| `lib/cart_screen.dart` | Quantity, coupon, totals |
| `lib/checkout_screen.dart` | Address form and demo payment |
| `lib/orders_screen.dart` | Order tracking |

Font: Inter (SIL Open Font License).
