import 'dart:math';
import 'package:material_ui/material_ui.dart';
import 'loop.dart';

class Ring extends StatelessWidget {
  const Ring({super.key, this.size = 120});
  final double size;

  @override
  Widget build(BuildContext context) => Loop(
    ms: 1000,
    builder: (t) => Transform.rotate(
      angle: t * 2 * pi,
      child: ShaderMask(
        shaderCallback: const SweepGradient(
          colors: [Color(0x0022E6FF), Color(0xFF22E6FF)],
        ).createShader,
        child: Container(
          width: size,
          height: size,
          decoration: BoxDecoration(
            shape: BoxShape.circle,
            border: Border.all(color: Colors.white, width: size / 11),
          ),
        ),
      ),
    ),
  );
}
