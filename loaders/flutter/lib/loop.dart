import 'package:material_ui/material_ui.dart';

/// Runs forever and gives you t, from 0 to 1.
class Loop extends StatefulWidget {
  const Loop({super.key, required this.ms, required this.builder});
  final int ms;
  final Widget Function(double t) builder;
  @override
  State<Loop> createState() => _LoopState();
}

class _LoopState extends State<Loop> with SingleTickerProviderStateMixin {
  late final time = Duration(milliseconds: widget.ms);
  late final clock = AnimationController(vsync: this, duration: time)..repeat();

  @override
  void dispose() {
    clock.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) =>
      AnimatedBuilder(animation: clock, builder: (_, _) => widget.builder(clock.value));
}
