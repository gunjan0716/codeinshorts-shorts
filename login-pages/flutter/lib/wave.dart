import 'package:material_ui/material_ui.dart';

import 'shared.dart';

const _navy = Color(0xFF0C1F3F);
const _blue = Color(0xFF0B4FD0);
const _background = BoxDecoration(color: Colors.white);

class WaveClipper extends CustomClipper<Path> {
  @override
  Path getClip(Size s) => Path()
    ..lineTo(0, s.height)
    ..quadraticBezierTo(s.width * .75, s.height, s.width, s.height * .55)
    ..lineTo(s.width, 0)
    ..close();

  @override
  bool shouldReclip(WaveClipper old) => false;
}

class WaveLogin extends StatefulWidget {
  const WaveLogin({super.key});
  @override
  State<WaveLogin> createState() => _WaveLoginState();
}

class _WaveLoginState extends State<WaveLogin> with LoginState {
  // Real app: use a passkeys package with a challenge from your server.
  Future<void> passkey() => login(true);

  Widget header() => ClipPath(
    clipper: WaveClipper(),
    child: Container(
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(28, 72, 28, 90),
      decoration: const BoxDecoration(
        gradient: LinearGradient(
          colors: [Color(0xFF1668FF), Color(0xFF21C8F6)],
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('Hello!', style: title.copyWith(color: Colors.white, fontSize: 46)),
          const Text('Good to see you again', style: TextStyle(color: Colors.white, fontSize: 16)),
        ],
      ),
    ),
  );

  @override
  Widget build(BuildContext context) {
    if (done) {
      return Welcome(background: _background, ink: _navy, badge: solid(_navy), onBadge: Colors.white);
    }
    return Scaffold(
      backgroundColor: Colors.white,
      body: SingleChildScrollView(
        child: Column(
          children: [
            header(),
            Padding(
              padding: const EdgeInsets.all(28),
              child: Column(
                children: [
                  FilledButton.icon(
                    onPressed: busy ? null : passkey,
                    icon: const Icon(Icons.fingerprint, size: 26),
                    label: const Text('Log in with a passkey'),
                    style: FilledButton.styleFrom(
                      minimumSize: const Size.fromHeight(60),
                      backgroundColor: const Color(0xFFE4EEFF),
                      foregroundColor: _blue,
                      textStyle: const TextStyle(fontSize: 17, fontWeight: FontWeight.w700),
                      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)),
                    ),
                  ),
                  const SizedBox(height: 18),
                  const Text('or use your password', style: TextStyle(color: Color(0xFF5A6B86))),
                  LoginForm(
                    button: 'Log in',
                    ink: _navy,
                    field: const Color(0xFFF4F8FF),
                    line: const Color(0xFFD3DEEE),
                    cta: solid(_navy),
                    onCta: Colors.white,
                    bad: const Color(0xFFC01F3A),
                    onDone: () => setState(() => done = true),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
