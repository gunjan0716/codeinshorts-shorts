import 'dart:math';
import 'package:material_ui/material_ui.dart';
import 'loop.dart';

class Flip extends StatelessWidget {
  const Flip({super.key});

  double ease(double t) => pi * Curves.easeInOut.transform(t.clamp(0, 1));

  @override
  Widget build(BuildContext context) => Loop(
    ms: 1500,
    builder: (t) => Transform(
      alignment: Alignment.center,
      transform: Matrix4.identity()
        ..setEntry(3, 2, .005)
        ..rotateX(ease(t * 2))
        ..rotateY(ease(t * 2 - 1)),
      child: Container(
        width: 80,
        height: 80,
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(16),
          gradient: const LinearGradient(colors: [Color(0xFFA78BFA), Color(0xFF5B21D6)]),
        ),
      ),
    ),
  );
}
