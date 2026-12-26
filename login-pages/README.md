# 5 smart login pages, in React and in Flutter

Glass, phone + OTP, neon, PIN keypad and wave + passkey. The same five designs in both.

These are demos. Nothing is sent anywhere, and the passkey button only simulates a login.

- Email and password: `demo@app.dev`, `Demo@123`
- OTP: `4321`, PIN: `2580`

**React 19**

```bash
cd react
npm install
npm run dev
```

**Flutter 3.50** (uses the `material_ui` package)

```bash
cd flutter
flutter create . --platforms web
flutter run -d chrome
```

For a real app: check every login on your server over HTTPS, limit wrong tries, and use a server challenge for passkeys.
