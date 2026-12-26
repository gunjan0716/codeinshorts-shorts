import 'dart:math';

import 'package:material_ui/material_ui.dart';

import 'shared.dart';

const _cyan = Color(0xFF22E6FF);
const _pink = Color(0xFFFF3DF2);
const _card = Color(0xFF0A0C18);
const _cta = LinearGradient(colors: [_cyan, _pink]);
const _background = BoxDecoration(
  gradient: RadialGradient(
    center: Alignment.topCenter,
    radius: 1.3,
    colors: [Color(0xFF1A1440), Color(0xFF05060D)],
  ),
);

class NeonLogin extends StatefulWidget {
  const NeonLogin({super.key});
  @override
  State<NeonLogin> createState() => _NeonLoginState();
}

class _NeonLoginState extends State<NeonLogin> with SingleTickerProviderStateMixin {
  bool done = false;
  late final turn = AnimationController(vsync: this, duration: const Duration(seconds: 4))
    ..repeat();

  @override
  void dispose() {
    turn.dispose();
    super.dispose();
  }

  Widget neonCard(Widget child) => AnimatedBuilder(
    animation: turn,
    builder: (_, child) => Container(
      padding: const EdgeInsets.all(3),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(28),
        boxShadow: [BoxShadow(color: _cyan.withValues(alpha: .25), blurRadius: 60)],
        gradient: SweepGradient(
          transform: GradientRotation(turn.value * 2 * pi),
          colors: const [_cyan, _card, _pink, _card, _cyan],
        ),
      ),
      child: child,
    ),
    child: Container(
      padding: const EdgeInsets.fromLTRB(24, 34, 24, 34),
      decoration: BoxDecoration(
        color: _card,
        borderRadius: BorderRadius.circular(25),
      ),
      child: child,
    ),
  );

  @override
  Widget build(BuildContext context) {
    if (done) {
      return const Welcome(background: _background, ink: Colors.white, badge: _cta, onBadge: _card);
    }
    return Scaffold(
      body: Container(
        decoration: _background,
        alignment: Alignment.center,
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(28),
          child: neonCard(
            Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Text(
                  'PLAYER LOGIN',
                  style: TextStyle(color: _cyan, fontWeight: FontWeight.w700, letterSpacing: 3),
                ),
                const SizedBox(height: 8),
                Text('Ready to play?', style: title.copyWith(color: Colors.white)),
                LoginForm(
                  button: 'Enter',
                  ink: Colors.white,
                  field: const Color(0xFF11152A),
                  line: const Color(0xFF2B3154),
                  cta: _cta,
                  onCta: _card,
                  bad: const Color(0xFFFF8AD8),
                  onDone: () => setState(() => done = true),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
