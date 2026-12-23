import { useEffect, useState } from 'react';
import { BackHandler, Pressable, StyleSheet, Text, View } from 'react-native';
import { DashboardScreen } from './DashboardScreen';
import { Service } from './data';
import { HistoryScreen } from './HistoryScreen';
import { PayScreen } from './PayScreen';
import { ProfileScreen } from './ProfileScreen';
import { colors } from './theme';
import { Icon } from './ui';

const tabs = [
  { id: 'home', name: 'Home', icon: 'grid' },
  { id: 'history', name: 'History', icon: 'clock' },
  { id: 'profile', name: 'Profile', icon: 'user' },
] as const;

export function Home() {
  const [tab, setTab] = useState<(typeof tabs)[number]['id']>('home');
  const [service, setService] = useState<Service | null>(null);

  // Android back button: close the service first, then go to Home.
  useEffect(() => {
    const sub = BackHandler.addEventListener('hardwareBackPress', () => {
      if (service) setService(null);
      else if (tab !== 'home') setTab('home');
      else return false;
      return true;
    });
    return () => sub.remove();
  }, [service, tab]);

  if (service) {
    return (
      <View style={{ flex: 1 }}>
        <View style={s.header}>
          <Pressable accessibilityLabel="Back" onPress={() => setService(null)}>
            <Icon name="arrow-left" size={26} />
          </Pressable>
          <Text style={s.title}>{service.name}</Text>
        </View>
        <PayScreen service={service} onDone={() => setService(null)} />
      </View>
    );
  }

  return (
    <View style={{ flex: 1 }}>
      <View style={{ flex: 1 }}>
        {tab === 'home' && <DashboardScreen onOpen={setService} />}
        {tab === 'history' && <HistoryScreen />}
        {tab === 'profile' && <ProfileScreen />}
      </View>
      <View style={s.tabs}>
        {tabs.map((item) => {
          const color = item.id === tab ? colors.text : colors.dim;
          return (
            <Pressable key={item.id} style={s.tab} accessibilityRole="tab"
              accessibilityLabel={item.name} onPress={() => setTab(item.id)}>
              <Icon name={item.icon} color={color} />
              <Text style={{ color, fontSize: 12, marginTop: 4 }}>{item.name}</Text>
            </Pressable>
          );
        })}
      </View>
    </View>
  );
}

const s = StyleSheet.create({
  header: { flexDirection: 'row', alignItems: 'center', gap: 14, padding: 20 },
  title: { color: colors.text, fontSize: 22, fontWeight: '700' },
  tabs: { flexDirection: 'row', borderTopWidth: 1, borderColor: colors.line, paddingVertical: 10 },
  tab: { flex: 1, alignItems: 'center' },
});
