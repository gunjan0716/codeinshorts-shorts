import 'dart:ui';

import 'package:material_ui/material_ui.dart';

import 'shared.dart';

const _background = BoxDecoration(
  gradient: LinearGradient(
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
    colors: [Color(0xFF5B21D6), Color(0xFF241063)],
  ),
);

class GlassLogin extends StatefulWidget {
  const GlassLogin({super.key});
  @override
  State<GlassLogin> createState() => _GlassLoginState();
}

class _GlassLoginState extends State<GlassLogin> with SingleTickerProviderStateMixin {
  bool done = false;
  late final float = AnimationController(vsync: this, duration: const Duration(seconds: 6))
    ..repeat(reverse: true);

  @override
  void dispose() {
    float.dispose();
    super.dispose();
  }

  Widget blob(Color color) => AnimatedBuilder(
    animation: float,
    builder: (_, child) => Transform.translate(
      offset: Offset(0, 46 * Curves.easeInOut.transform(float.value)),
      child: child,
    ),
    child: CircleAvatar(radius: 130, backgroundColor: color),
  );

  Widget glassCard(Widget child) {
    final corners = BorderRadius.circular(30);
    return ClipRRect(
      borderRadius: corners,
      child: BackdropFilter(
        filter: ImageFilter.blur(sigmaX: 24, sigmaY: 24),
        child: Container(
          padding: const EdgeInsets.fromLTRB(24, 30, 24, 30),
          decoration: BoxDecoration(
            color: Colors.white.withValues(alpha: .14),
            borderRadius: corners,
            border: Border.all(color: Colors.white38),
          ),
          child: child,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final white = solid(Colors.white);
    const violet = Color(0xFF4316B0);
    if (done) {
      return Welcome(background: _background, ink: Colors.white, badge: white, onBadge: violet);
    }
    return Scaffold(
      body: Container(
        decoration: _background,
        child: Stack(
          children: [
            Positioned(top: 70, right: -80, child: blob(const Color(0xFFFF4F9A))),
            Positioned(bottom: 60, left: -90, child: blob(const Color(0xFF22B8FF))),
            Center(
              child: SingleChildScrollView(
                padding: const EdgeInsets.all(28),
                child: glassCard(
                  Column(
                    mainAxisSize: MainAxisSize.min,
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Text('Welcome back', style: title.copyWith(color: Colors.white)),
                      const Text('Log in to continue', style: TextStyle(color: Colors.white)),
                      LoginForm(
                        button: 'Log in',
                        ink: Colors.white,
                        field: Colors.white12,
                        line: Colors.white30,
                        cta: white,
                        onCta: violet,
                        bad: const Color(0xFFFFD1DC),
                        onDone: () => setState(() => done = true),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
