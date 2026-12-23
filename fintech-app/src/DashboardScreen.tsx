import { useState } from 'react';
import { Pressable, ScrollView, StyleSheet, Text, View } from 'react-native';
import { rupees, Service, services } from './data';
import { colors } from './theme';
import { Icon, TxnRow } from './ui';
import { useWallet } from './WalletContext';

export function DashboardScreen({ onOpen }: { onOpen: (service: Service) => void }) {
  const { balance, txns } = useWallet();
  const [hidden, setHidden] = useState(true);

  return (
    <ScrollView contentContainerStyle={s.page}>
      <Text style={s.hello}>Hello, Asha</Text>

      <View style={s.balanceCard}>
        <Text style={s.cardLabel}>Available balance</Text>
        <View style={s.balanceRow}>
          <Text style={s.balance}>{hidden ? '₹ • • • • •' : rupees(balance)}</Text>
          <Pressable accessibilityLabel="Show or hide balance" onPress={() => setHidden(!hidden)}>
            <Icon name={hidden ? 'eye' : 'eye-off'} color="#fff" />
          </Pressable>
        </View>
      </View>

      <Text style={s.heading}>All services</Text>
      <View style={s.grid}>
        {services.map((item) => (
          <Pressable key={item.id} style={s.tile} accessibilityRole="button"
            accessibilityLabel={item.name} onPress={() => onOpen(item)}>
            <View style={[s.icon, { backgroundColor: item.color + '26' }]}>
              <Icon name={item.icon} color={item.color} />
            </View>
            <Text style={s.tileText}>{item.name}</Text>
          </Pressable>
        ))}
      </View>

      <Text style={s.heading}>Recent activity</Text>
      {txns.slice(0, 3).map((txn) => <TxnRow key={txn.id} txn={txn} />)}
    </ScrollView>
  );
}

const s = StyleSheet.create({
  page: { padding: 20 },
  hello: { color: colors.text, fontSize: 24, fontWeight: '800', marginBottom: 16 },
  balanceCard: { backgroundColor: colors.primary, borderRadius: 20, padding: 20 },
  cardLabel: { color: '#E3DFFF', fontSize: 14 },
  balanceRow: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginTop: 8 },
  balance: { color: '#fff', fontSize: 30, fontWeight: '800' },
  heading: { color: colors.text, fontSize: 18, fontWeight: '700', marginTop: 24, marginBottom: 14 },
  grid: { flexDirection: 'row', flexWrap: 'wrap', rowGap: 18 },
  tile: { width: '25%', alignItems: 'center' },
  icon: { width: 52, height: 52, borderRadius: 16, alignItems: 'center', justifyContent: 'center' },
  tileText: { color: colors.text, fontSize: 12, marginTop: 8, textAlign: 'center' },
});
