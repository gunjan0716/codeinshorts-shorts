import { useState } from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { useAuth } from './AuthContext';
import { colors } from './theme';
import { Button, Field, Icon } from './ui';

const MAX_TRIES = 3;
const digits = (text: string) => text.replace(/\D/g, '');

export function LoginScreen() {
  const { login } = useAuth();
  const [phone, setPhone] = useState('');
  const [pin, setPin] = useState('');
  const [error, setError] = useState('');
  const [tries, setTries] = useState(0);
  const [busy, setBusy] = useState(false);

  const locked = tries >= MAX_TRIES;
  const valid = phone.length === 10 && pin.length === 4;

  const submit = async () => {
    setBusy(true);
    setError('');
    try {
      await login(phone, pin);
    } catch {
      const left = MAX_TRIES - tries - 1;
      setTries(tries + 1);
      setPin('');
      setError(left > 0 ? `Wrong number or PIN. ${left} tries left` : 'Locked. Restart the app');
      setBusy(false);
    }
  };

  return (
    <View style={s.page}>
      <View style={s.logo}><Icon name="shield" size={34} color="#fff" /></View>
      <Text style={s.title}>Welcome back</Text>
      <Text style={s.sub}>Log in to FinDemo</Text>
      <Field label="Mobile number" value={phone} onChangeText={(t) => setPhone(digits(t))}
        keyboardType="number-pad" maxLength={10} placeholder="10 digit number" />
      <Field label="PIN" value={pin} onChangeText={(t) => setPin(digits(t))}
        keyboardType="number-pad" maxLength={4} secureTextEntry placeholder="4 digit PIN" />
      {!!error && <Text style={s.error}>{error}</Text>}
      <Button title={busy ? 'Checking...' : 'Log in'} onPress={submit} disabled={!valid || busy || locked} />
      <Text style={s.hint}>Demo: 9876543210 / 1234</Text>
    </View>
  );
}

const s = StyleSheet.create({
  page: { flex: 1, padding: 24, justifyContent: 'center' },
  logo: {
    width: 68, height: 68, borderRadius: 20, backgroundColor: colors.primary,
    alignItems: 'center', justifyContent: 'center', marginBottom: 24,
  },
  title: { color: colors.text, fontSize: 30, fontWeight: '800' },
  sub: { color: colors.dim, fontSize: 16, marginTop: 4, marginBottom: 28 },
  error: { color: colors.red, marginBottom: 14, fontSize: 15 },
  hint: { color: colors.dim, textAlign: 'center', marginTop: 18 },
});
