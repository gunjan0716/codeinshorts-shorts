class Variant {
  const Variant(this.name, this.color, this.image);
  final String name;
  final int color;
  final String image;
}

class Product {
  const Product(this.id, this.name, this.category, this.price, this.rating,
      this.about, this.variants,
      {this.mrp});
  final String id, name, category, about;
  final int price; // in rupees
  final int? mrp;
  final double rating;
  final List<Variant> variants;

  String get image => variants.first.image;
  int get off => mrp == null ? 0 : ((mrp! - price) * 100 / mrp!).round();
}

const categories = ['All', 'Drinkware', 'Decor', 'Scents', 'Kitchen', 'Lighting'];

const products = [
  Product('mug', 'Hana Speckled Mug', 'Drinkware', 649, 4.8,
      'Hand-thrown stoneware with a satin speckled glaze. Holds 350 ml.',
      [
        Variant('Sage', 0xFFA9B8A0, 'mug-sage'),
        Variant('Sand', 0xFFD8C4A6, 'mug-sand'),
        Variant('Charcoal', 0xFF4A4744, 'mug-charcoal'),
      ],
      mrp: 799),
  Product('bottle', 'Trail Bottle 750 ml', 'Drinkware', 1499, 4.7,
      'Double-wall steel. Keeps drinks cold for 24 h and hot for 12 h.',
      [
        Variant('Forest', 0xFF2F4A3E, 'bottle-forest'),
        Variant('Clay', 0xFFC88F6C, 'bottle-clay'),
        Variant('Ink', 0xFF24324A, 'bottle-ink'),
      ],
      mrp: 1799),
  Product('vase', 'Terra Bottle Vase', 'Decor', 1899, 4.9,
      'Raw-finish stoneware. Perfect for fresh or dried stems.',
      [
        Variant('Terracotta', 0xFFC27A56, 'vase-terracotta'),
        Variant('Cream', 0xFFE6DCCB, 'vase-cream'),
      ]),
  Product('lamp', 'Moss Table Lamp', 'Lighting', 3999, 4.8,
      'Glazed ceramic base with a linen-look shade. Warm LED bulb included.',
      [Variant('Moss', 0xFF7C8A5C, 'lamp-moss')],
      mrp: 4599),
  Product('candle', 'Amber Woods Candle', 'Scents', 1299, 4.7,
      'Warm amber, vanilla bean and smoked oak in tinted glass.',
      [
        Variant('Amber', 0xFFB56A2C, 'candle-amber'),
        Variant('Fig', 0xFFC9A98A, 'candle-fig'),
      ],
      mrp: 1499),
  Product('budvase', 'Petal Bud Vase', 'Decor', 899, 4.6,
      'A small glossy vase for a single stem.',
      [
        Variant('Blue', 0xFF5D7FA3, 'budvase-blue'),
        Variant('Blush', 0xFFE3B8A8, 'budvase-blush'),
      ]),
  Product('planter', 'Mesa Planter', 'Decor', 1049, 4.7,
      'Stoneware planter with a matching saucer and drainage hole.',
      [Variant('Speckle', 0xFFDDD2C1, 'planter-speckle')],
      mrp: 1249),
  Product('bowl', 'Oat Serving Bowl', 'Kitchen', 1349, 4.9,
      'Wide, shallow bowl for salads, fruit or pasta night.',
      [Variant('Oat', 0xFFD3BC9C, 'bowl-oat')]),
  Product('dripper', 'Slow Pour Dripper', 'Kitchen', 1149, 4.8,
      'Porcelain pour-over cone that fits most mugs.',
      [Variant('White', 0xFFF4F1EC, 'dripper-white')]),
  Product('diffuser', 'Smoke Reed Diffuser', 'Scents', 1599, 4.6,
      'Smoked glass, 7 reeds, vetiver and bergamot.',
      [Variant('Smoke', 0xFF8C8077, 'diffuser-smoke')]),
];

/// 12345 -> ₹12,345 and 1234567 -> ₹12,34,567
String rupees(int n) {
  final s = n.toString();
  if (s.length <= 3) return '₹$s';
  final head = s.substring(0, s.length - 3);
  final grouped =
      head.replaceAllMapped(RegExp(r'\B(?=(\d\d)+$)'), (_) => ',');
  return '₹$grouped,${s.substring(s.length - 3)}';
}
