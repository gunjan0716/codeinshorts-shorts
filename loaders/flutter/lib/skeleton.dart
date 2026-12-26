import 'package:material_ui/material_ui.dart';
import 'loop.dart';

class Skeleton extends StatelessWidget {
  const Skeleton({super.key});

  Widget block(double width, double height) => Container(
    width: width,
    height: height,
    decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(8)),
  );

  @override
  Widget build(BuildContext context) => Loop(
    ms: 1500,
    builder: (t) => ShaderMask(
      shaderCallback: LinearGradient(
        begin: Alignment(t * 4 - 3, 0),
        end: Alignment(t * 4 - 1, .3),
        colors: const [Color(0xFF3A4670), Color(0xFF1A2140), Color(0xFF3A4670)],
      ).createShader,
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.start,
        spacing: 14,
        children: [block(270, 80), block(270, 16), block(162, 16)],
      ),
    ),
  );
}
