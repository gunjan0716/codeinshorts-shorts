import 'dart:math';
import 'package:material_ui/material_ui.dart';
import 'loop.dart';

class Bars extends StatelessWidget {
  const Bars({super.key});

  @override
  Widget build(BuildContext context) => Loop(
    ms: 1000,
    builder: (t) => Row(
      mainAxisSize: MainAxisSize.min,
      spacing: 10,
      children: [
        for (var n = 0; n < 5; n++)
          Transform.scale(
            scaleY: .65 + .35 * cos((t - n * .12) * 2 * pi),
            child: Container(
              width: 14,
              height: 90,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(7),
                gradient: const LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [Color(0xFFFFD166), Color(0xFFFF7A3D)],
                ),
              ),
            ),
          ),
      ],
    ),
  );
}
