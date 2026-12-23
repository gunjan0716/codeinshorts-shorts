import { Feather } from '@expo/vector-icons';
import { Pressable, StyleSheet, Text, TextInput, TextInputProps, View } from 'react-native';
import { rupees, Txn } from './data';
import { colors } from './theme';

export function Icon({ name, color = colors.text, size = 22 }: { name: string; color?: string; size?: number }) {
  return <Feather name={name as keyof typeof Feather.glyphMap} size={size} color={color} />;
}

export function Button(p: { title: string; onPress: () => void; disabled?: boolean; danger?: boolean }) {
  return (
    <Pressable
      accessibilityRole="button"
      disabled={p.disabled}
      onPress={p.onPress}
      style={[s.button, p.danger && { backgroundColor: colors.red }, p.disabled && { opacity: 0.4 }]}
    >
      <Text style={s.buttonText}>{p.title}</Text>
    </Pressable>
  );
}

export function Field({ label, ...input }: { label: string } & TextInputProps) {
  return (
    <View style={{ marginBottom: 16 }}>
      <Text style={s.label}>{label}</Text>
      <TextInput accessibilityLabel={label} placeholderTextColor={colors.dim} style={s.input} {...input} />
    </View>
  );
}

export function TxnRow({ txn }: { txn: Txn }) {
  const credit = txn.paise > 0;
  const tint = credit ? colors.green : colors.red;
  return (
    <View style={s.row}>
      <View style={[s.dot, { backgroundColor: tint + '22' }]}>
        <Icon name={credit ? 'arrow-down-left' : 'arrow-up-right'} color={tint} size={20} />
      </View>
      <View style={{ flex: 1 }}>
        <Text style={s.rowTitle}>{txn.title}</Text>
        <Text style={{ color: colors.dim }}>{txn.date}</Text>
      </View>
      <Text style={[s.rowTitle, { color: credit ? colors.green : colors.text }]}>
        {credit ? '+' : '-'} {rupees(txn.paise)}
      </Text>
    </View>
  );
}

const s = StyleSheet.create({
  button: { backgroundColor: colors.primary, padding: 16, borderRadius: 14, alignItems: 'center' },
  buttonText: { color: '#fff', fontSize: 17, fontWeight: '700' },
  label: { color: colors.dim, marginBottom: 8, fontSize: 14 },
  input: {
    backgroundColor: colors.card, borderColor: colors.line, borderWidth: 1, borderRadius: 14,
    color: colors.text, fontSize: 18, padding: 14,
  },
  row: {
    flexDirection: 'row', alignItems: 'center', gap: 12, padding: 14, marginBottom: 10,
    backgroundColor: colors.card, borderRadius: 14,
  },
  dot: { width: 40, height: 40, borderRadius: 20, alignItems: 'center', justifyContent: 'center' },
  rowTitle: { color: colors.text, fontSize: 16, fontWeight: '600' },
});
