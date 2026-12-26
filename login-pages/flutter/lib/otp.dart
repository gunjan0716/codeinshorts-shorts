import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'shared.dart';

const _ink = Color(0xFF1D1712);
const _orange = Color(0xFFFF6B1A);
const _background = BoxDecoration(color: Color(0xFFFFF8F1));

class OtpLogin extends StatefulWidget {
  const OtpLogin({super.key});
  @override
  State<OtpLogin> createState() => _OtpLoginState();
}

class _OtpLoginState extends State<OtpLogin> with LoginState {
  final phone = TextEditingController();
  final code = TextEditingController();
  bool sent = false;
  String phoneError = '';

  @override
  void dispose() {
    phone.dispose();
    code.dispose();
    super.dispose();
  }

  void send() => setState(() {
    sent = RegExp(r'^[6-9]\d{9}$').hasMatch(phone.text);
    phoneError = sent ? '' : 'Enter a 10-digit mobile number';
  });

  Future<void> type(String value) async {
    setState(() {});
    if (value.length == 4 && !await login(value == '4321')) code.clear();
  }

  Widget box(int i) {
    final on = i == code.text.length;
    return AnimatedContainer(
      duration: const Duration(milliseconds: 150),
      width: 74,
      height: 80,
      alignment: Alignment.center,
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(22),
        border: Border.all(color: on ? _orange : const Color(0xFFE9DCCF), width: 2),
      ),
      child: Text(i < code.text.length ? code.text[i] : '', style: title),
    );
  }

  Widget boxes() => Stack(
    children: [
      Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [for (var i = 0; i < 4; i++) box(i)],
      ),
      Positioned.fill(
        child: Opacity(
          opacity: 0,
          child: TextField(
            controller: code,
            autofocus: true,
            readOnly: busy,
            onChanged: type,
            keyboardType: TextInputType.number,
            autofillHints: const [AutofillHints.oneTimeCode],
            inputFormatters: [
              FilteringTextInputFormatter.digitsOnly,
              LengthLimitingTextInputFormatter(4),
            ],
          ),
        ),
      ),
    ],
  );

  @override
  Widget build(BuildContext context) {
    if (done) {
      return Welcome(background: _background, ink: _ink, badge: solid(_ink), onBadge: Colors.white);
    }
    const bad = TextStyle(color: Color(0xFFB93309), fontWeight: FontWeight.w600);
    return Scaffold(
      backgroundColor: _background.color,
      body: SizedBox(
        width: double.infinity,
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(28, 110, 28, 28),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Transform.rotate(
                angle: -.1,
                child: Container(
                  width: 72,
                  height: 72,
                  decoration: BoxDecoration(color: _orange, borderRadius: BorderRadius.circular(24)),
                  child: const Icon(Icons.sms_outlined, color: Colors.white, size: 34),
                ),
              ),
              const SizedBox(height: 28),
              Text(sent ? 'Enter the code' : "What's your number?", style: title.copyWith(color: _ink)),
              const SizedBox(height: 6),
              Text(
                sent ? 'Sent to +91 ${phone.text}' : "We'll text you a 4-digit code",
                style: const TextStyle(color: _ink, fontSize: 16),
              ),
              const SizedBox(height: 32),
              if (sent) ...[
                boxes(),
                const SizedBox(height: 14),
                Text(busy ? 'Checking...' : error, style: bad),
              ] else ...[
                TextField(
                  controller: phone,
                  keyboardType: TextInputType.phone,
                  autofillHints: const [AutofillHints.telephoneNumberNational],
                  style: const TextStyle(color: _ink, fontSize: 26, fontWeight: FontWeight.w700),
                  decoration: const InputDecoration(
                    prefixText: '+91  ',
                    prefixStyle: TextStyle(color: Color(0xFF8A7A6C), fontSize: 26, fontWeight: FontWeight.w700),
                    hintText: '98765 43210',
                    hintStyle: TextStyle(color: Color(0xFFCBBBAB)),
                    floatingLabelBehavior: FloatingLabelBehavior.always,
                    enabledBorder: UnderlineInputBorder(borderSide: BorderSide(color: _ink, width: 3)),
                    focusedBorder: UnderlineInputBorder(borderSide: BorderSide(color: _orange, width: 3)),
                  ),
                ),
                const SizedBox(height: 10),
                Text(phoneError, style: bad),
                const SizedBox(height: 10),
                CtaButton(text: 'Send code', gradient: solid(_ink), ink: Colors.white, onTap: send),
              ],
            ],
          ),
        ),
      ),
    );
  }
}
