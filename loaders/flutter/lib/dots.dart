import 'dart:math';
import 'package:material_ui/material_ui.dart';
import 'loop.dart';

class Dots extends StatelessWidget {
  const Dots({super.key});

  @override
  Widget build(BuildContext context) => Loop(
    ms: 1200,
    builder: (t) => Row(
      mainAxisSize: MainAxisSize.min,
      spacing: 14,
      children: [
        for (var n = 0; n < 3; n++)
          Transform.translate(
            offset: Offset(0, -36 * max(0, sin((t - n * .12) * 2 * pi))),
            child: const CircleAvatar(
              radius: 12,
              backgroundColor: Color(0xFFFF5FA2),
            ),
          ),
      ],
    ),
  );
}
