import 'package:material_ui/material_ui.dart';

class Progress extends StatelessWidget {
  const Progress({super.key, required this.value});
  final int value;

  @override
  Widget build(BuildContext context) => SizedBox.square(
    dimension: 130,
    child: Stack(
      fit: StackFit.expand,
      children: [
        TweenAnimationBuilder(
          tween: Tween<double>(end: value / 100),
          duration: const Duration(milliseconds: 300),
          builder: (_, now, _) => CircularProgressIndicator(
            value: now,
            strokeWidth: 11,
            strokeCap: StrokeCap.round,
            color: const Color(0xFF4DA3FF),
            backgroundColor: const Color(0xFF232C4D),
          ),
        ),
        Center(child: Text('$value%', style: const TextStyle(color: Colors.white, fontSize: 28))),
      ],
    ),
  );
}
