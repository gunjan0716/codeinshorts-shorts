import 'package:material_ui/material_ui.dart';
import 'loop.dart';

class Pulse extends StatelessWidget {
  const Pulse({super.key});

  Widget circle(double t) => Transform.scale(
    scale: .1 + .9 * Curves.easeOut.transform(t),
    child: Opacity(
      opacity: .9 * (1 - Curves.easeOut.transform(t)),
      child: const CircleAvatar(
        radius: 65,
        backgroundColor: Color(0xFF34E5A1),
      ),
    ),
  );

  @override
  Widget build(BuildContext context) => Loop(
    ms: 1800,
    builder: (t) => Stack(
      children: [for (var n = 0; n < 3; n++) circle((t + n / 3) % 1)],
    ),
  );
}
