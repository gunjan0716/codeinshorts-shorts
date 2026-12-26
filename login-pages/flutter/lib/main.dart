import 'package:material_ui/material_ui.dart';

import 'glass.dart';
import 'neon.dart';
import 'otp.dart';
import 'pin.dart';
import 'shared.dart';
import 'wave.dart';

void main() => runApp(const LoginGallery());

const pages = <(String, Color, Widget)>[
  ('Glass', Color(0xFF5B21D6), GlassLogin()),
  ('Phone + OTP', Color(0xFFD9520A), OtpLogin()),
  ('Neon', Color(0xFF1A1440), NeonLogin()),
  ('PIN keypad', Color(0xFF0A7A53), PinLogin()),
  ('Wave + passkey', Color(0xFF1668FF), WaveLogin()),
];

class LoginGallery extends StatelessWidget {
  const LoginGallery({super.key});

  @override
  Widget build(BuildContext context) => MaterialApp(
    title: '5 Smart Login Pages',
    debugShowCheckedModeBanner: false,
    home: Builder(
      builder: (context) => Scaffold(
        backgroundColor: const Color(0xFF0D1020),
        body: ListView(
          padding: const EdgeInsets.fromLTRB(28, 90, 28, 28),
          children: [
            Text('5 smart login pages', style: title.copyWith(color: Colors.white)),
            const Padding(
              padding: EdgeInsets.symmetric(vertical: 14),
              child: Text(
                'Demo login: demo@app.dev, Demo@123\nOTP: 4321. PIN: 2580',
                style: TextStyle(color: Colors.white70),
              ),
            ),
            for (final (name, color, page) in pages)
              Padding(
                padding: const EdgeInsets.only(bottom: 14),
                child: CtaButton(
                  text: name,
                  gradient: solid(color),
                  ink: Colors.white,
                  onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => page)),
                ),
              ),
          ],
        ),
      ),
    ),
  );
}
