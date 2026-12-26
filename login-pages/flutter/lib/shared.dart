import 'package:material_ui/material_ui.dart';

// Demo only. A real app checks these on its server, over HTTPS.
mixin LoginState<T extends StatefulWidget> on State<T> {
  bool busy = false;
  bool done = false;
  String error = '';

  Future<bool> login(bool ok) async {
    setState(() {
      busy = true;
      error = '';
    });
    await Future.delayed(const Duration(milliseconds: 900));
    if (!mounted) return ok;
    setState(() {
      busy = false;
      done = ok;
      error = ok ? '' : 'Wrong details. Please try again.';
    });
    return ok;
  }
}

/// Email, password, error and button. Used by Glass, Neon and Wave.
class LoginForm extends StatefulWidget {
  const LoginForm({
    super.key,
    required this.button,
    required this.ink,
    required this.field,
    required this.line,
    required this.cta,
    required this.onCta,
    required this.bad,
    required this.onDone,
  });
  final String button;
  final Color ink, field, line, onCta, bad;
  final Gradient cta;
  final VoidCallback onDone;

  @override
  State<LoginForm> createState() => _LoginFormState();
}

class _LoginFormState extends State<LoginForm> with LoginState {
  final email = TextEditingController();
  final password = TextEditingController();
  bool show = false;

  @override
  void dispose() {
    email.dispose();
    password.dispose();
    super.dispose();
  }

  Future<void> submit() async {
    final ok = email.text == 'demo@app.dev' && password.text == 'Demo@123';
    if (await login(ok)) widget.onDone();
  }

  Widget input(String label, TextEditingController c, String hint, {bool secret = false}) {
    final w = widget;
    border(Color color) => OutlineInputBorder(
      borderRadius: BorderRadius.circular(16),
      borderSide: BorderSide(color: color, width: 1.5),
    );
    return Padding(
      padding: const EdgeInsets.only(top: 18),
      child: TextField(
        controller: c,
        obscureText: secret && !show,
        autofillHints: [hint],
        cursorColor: w.ink,
        style: TextStyle(color: w.ink),
        decoration: InputDecoration(
          labelText: label,
          labelStyle: TextStyle(color: w.ink, fontWeight: FontWeight.w600),
          filled: true,
          fillColor: w.field,
          enabledBorder: border(w.line),
          focusedBorder: border(w.ink),
          suffixIcon: secret
              ? IconButton(
                  tooltip: show ? 'Hide password' : 'Show password',
                  icon: Icon(show ? Icons.visibility_off : Icons.visibility, color: w.ink),
                  onPressed: () => setState(() => show = !show),
                )
              : null,
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final w = widget;
    return AutofillGroup(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          input('Email', email, AutofillHints.username),
          input('Password', password, AutofillHints.password, secret: true),
          const SizedBox(height: 12),
          Text(error, style: TextStyle(color: w.bad, fontWeight: FontWeight.w600)),
          const SizedBox(height: 12),
          CtaButton(
            text: busy ? 'Checking...' : w.button,
            gradient: w.cta,
            ink: w.onCta,
            onTap: busy ? null : submit,
          ),
        ],
      ),
    );
  }
}

class CtaButton extends StatelessWidget {
  const CtaButton({super.key, required this.text, required this.gradient, required this.ink, this.onTap});
  final String text;
  final Gradient gradient;
  final Color ink;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) => DecoratedBox(
    decoration: BoxDecoration(gradient: gradient, borderRadius: BorderRadius.circular(18)),
    child: TextButton(
      onPressed: onTap,
      style: TextButton.styleFrom(
        minimumSize: const Size.fromHeight(56),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)),
      ),
      child: Text(text, style: TextStyle(color: ink, fontSize: 17, fontWeight: FontWeight.w700)),
    ),
  );
}

LinearGradient solid(Color c) => LinearGradient(colors: [c, c]);

const title = TextStyle(fontSize: 32, fontWeight: FontWeight.w800, letterSpacing: -.8);

class Welcome extends StatelessWidget {
  const Welcome({super.key, required this.background, required this.ink, required this.badge, required this.onBadge});
  final Decoration background;
  final Color ink, onBadge;
  final Gradient badge;

  @override
  Widget build(BuildContext context) => Scaffold(
    body: Container(
      decoration: background,
      width: double.infinity,
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          TweenAnimationBuilder(
            tween: Tween(begin: 0.0, end: 1.0),
            duration: const Duration(milliseconds: 500),
            curve: Curves.easeOutBack,
            builder: (_, v, child) => Transform.scale(scale: v, child: child),
            child: Container(
              width: 104,
              height: 104,
              decoration: BoxDecoration(gradient: badge, shape: BoxShape.circle),
              child: Icon(Icons.check_rounded, size: 60, color: onBadge),
            ),
          ),
          const SizedBox(height: 24),
          Text("You're in!", style: title.copyWith(color: ink)),
          Text('Login successful', style: TextStyle(color: ink, fontSize: 16)),
        ],
      ),
    ),
  );
}
