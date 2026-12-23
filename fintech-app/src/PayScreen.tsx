import { useState } from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { rupees, Service } from './data';
import { colors } from './theme';
import { Button, Field, Icon } from './ui';
import { useWallet } from './WalletContext';

const digits = (text: string) => text.replace(/\D/g, '');

export function PayScreen({ service, onDone }: { service: Service; onDone: () => void }) {
  const { balance, pay } = useWallet();
  const [account, setAccount] = useState('');
  const [amount, setAmount] = useState('');
  const [step, setStep] = useState<'form' | 'confirm' | 'done'>('form');

  const paise = Number(amount) * 100;
  const tooMuch = paise > balance;
  const valid = account.length === service.digits && paise > 0 && !tooMuch;

  const confirm = () => {
    pay({ title: service.name, paise });
    setStep('done');
  };

  if (step === 'done') {
    return (
      <View style={s.center}>
        <View style={s.tick}><Icon name="check" size={48} color="#fff" /></View>
        <Text style={s.title}>Payment successful</Text>
        <Text style={s.amount}>{rupees(paise)}</Text>
        <Text style={s.dim}>{service.name} • {account}</Text>
        <View style={s.wide}><Button title="Done" onPress={onDone} /></View>
      </View>
    );
  }

  if (step === 'confirm') {
    return (
      <View style={s.center}>
        <Text style={s.dim}>You are paying</Text>
        <Text style={s.amount}>{rupees(paise)}</Text>
        <Text style={s.dim}>{service.name} • {account}</Text>
        <View style={s.wide}>
          <Button title="Confirm and pay" onPress={confirm} />
          <Text style={s.link} onPress={() => setStep('form')}>Change details</Text>
        </View>
      </View>
    );
  }

  return (
    <View style={s.page}>
      <Field label={service.label} value={account} onChangeText={(t) => setAccount(digits(t))}
        keyboardType="number-pad" maxLength={service.digits} placeholder={`${service.digits} digits`} />
      <Field label="Amount (₹)" value={amount} onChangeText={(t) => setAmount(digits(t))}
        keyboardType="number-pad" maxLength={6} placeholder="0" />
      {tooMuch && <Text style={s.error}>Not enough balance</Text>}
      <Button title="Continue" onPress={() => setStep('confirm')} disabled={!valid} />
    </View>
  );
}

const s = StyleSheet.create({
  page: { flex: 1, padding: 20 },
  center: { flex: 1, padding: 24, alignItems: 'center', justifyContent: 'center' },
  wide: { alignSelf: 'stretch', marginTop: 32 },
  tick: {
    width: 92, height: 92, borderRadius: 46, backgroundColor: colors.green,
    alignItems: 'center', justifyContent: 'center', marginBottom: 20,
  },
  title: { color: colors.text, fontSize: 22, fontWeight: '700' },
  amount: { color: colors.text, fontSize: 40, fontWeight: '800', marginVertical: 8 },
  dim: { color: colors.dim, fontSize: 16 },
  error: { color: colors.red, marginBottom: 14, fontSize: 15 },
  link: { color: colors.dim, textAlign: 'center', fontSize: 16, padding: 16 },
});
