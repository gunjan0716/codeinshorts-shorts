# FinDemo: a fintech app from login to logout

A small Expo (React Native + TypeScript) app for Android. **Demo only:** the server is fake and no real money moves.

| Screen | What it does |
|---|---|
| Login | Mobile number + PIN, locks after 3 wrong tries |
| Dashboard | Hidden balance, 8 services, recent activity |
| Pay | Form, confirm, success. Blocks amounts above the balance |
| History | All payments, newest first |
| Profile | Log out, which clears the token and the wallet |

## Run it

```bash
npm install
npx expo start   # scan the QR code with Expo Go on Android
```

Demo login: `9876543210` / `1234`

## Before real use

- Replace `src/api.ts` with HTTPS calls to your own backend.
- Check the PIN, the balance and the number of tries on the server. Here, restarting the app resets the lock.
- Use a licensed payment partner.
