import 'dart:math';

import 'package:material_ui/material_ui.dart';

import 'shared.dart';

const _deep = Color(0xFF04402C);
const _background = BoxDecoration(
  gradient: LinearGradient(
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
    colors: [Color(0xFF0C8F62), _deep],
  ),
);
const _keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', 'del'];

class PinLogin extends StatefulWidget {
  const PinLogin({super.key});
  @override
  State<PinLogin> createState() => _PinLoginState();
}

class _PinLoginState extends State<PinLogin> with LoginState {
  String pin = '';

  Future<void> press(String key) async {
    if (busy) return;
    if (key == 'del') {
      if (pin.isNotEmpty) {
        setState(() => pin = pin.substring(0, pin.length - 1));
      }
      return;
    }
    setState(() => pin += key);
    if (pin.length == 4 && !await login(pin == '2580')) {
      setState(() => pin = '');
    }
  }

  Widget dots() => TweenAnimationBuilder(
    key: ValueKey(error),
    tween: Tween(begin: error.isEmpty ? 0.0 : 1.0, end: 0.0),
    duration: const Duration(milliseconds: 400),
    builder: (_, v, child) => Transform.translate(
      offset: Offset(sin(v * pi * 5) * 14 * v, 0),
      child: child,
    ),
    child: Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        for (var i = 0; i < 4; i++)
          Container(
            width: 18,
            height: 18,
            margin: const EdgeInsets.all(10),
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              color: i < pin.length ? Colors.white : null,
              border: Border.all(color: Colors.white, width: 2),
            ),
          ),
      ],
    ),
  );

  Widget keyButton(String k) => k.isEmpty
      ? const SizedBox.shrink()
      : TextButton(
          onPressed: () => press(k),
          style: TextButton.styleFrom(
            shape: const CircleBorder(),
            backgroundColor: Colors.white.withValues(alpha: .14),
            foregroundColor: Colors.white,
          ),
          child: k == 'del'
              ? const Icon(Icons.backspace_outlined, semanticLabel: 'Delete')
              : Text(k, style: const TextStyle(fontSize: 30, fontWeight: FontWeight.w600)),
        );

  @override
  Widget build(BuildContext context) {
    const white = TextStyle(color: Colors.white, fontSize: 16);
    if (done) {
      return Welcome(background: _background, ink: Colors.white, badge: solid(Colors.white), onBadge: _deep);
    }
    return Scaffold(
      body: Container(
        decoration: _background,
        alignment: Alignment.center,
        child: SingleChildScrollView(
          child: Column(
            children: [
              const CircleAvatar(
                radius: 42,
                backgroundColor: Colors.white,
                child: Text(
                  'AS',
                  style: TextStyle(color: Color(0xFF0A7A53), fontSize: 28, fontWeight: FontWeight.w800),
                ),
              ),
              const SizedBox(height: 18),
              Text('Hi, Asha', style: title.copyWith(color: Colors.white)),
              Text(busy ? 'Checking...' : (error.isEmpty ? 'Enter your PIN' : error), style: white),
              const SizedBox(height: 20),
              dots(),
              const SizedBox(height: 26),
              SizedBox(
                width: 288,
                child: GridView.count(
                  crossAxisCount: 3,
                  shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  mainAxisSpacing: 16,
                  crossAxisSpacing: 24,
                  children: [for (final k in _keys) keyButton(k)],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
