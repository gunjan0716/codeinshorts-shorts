import { useState } from 'react';
import { StyleSheet, Text, View } from 'react-native';
import { useAuth } from './AuthContext';
import { colors } from './theme';
import { Button, Icon } from './ui';

export function ProfileScreen() {
  const { logout } = useAuth();
  const [asking, setAsking] = useState(false);

  return (
    <View style={s.page}>
      <View style={s.avatar}><Icon name="user" size={40} color="#fff" /></View>
      <Text style={s.name}>Asha Demo</Text>
      <Text style={s.dim}>+91 98765 43210</Text>

      <View style={s.box}>
        {asking ? (
          <>
            <Text style={s.question}>Log out of FinDemo?</Text>
            <Button danger title="Yes, log out" onPress={logout} />
            <Text style={s.link} onPress={() => setAsking(false)}>Stay logged in</Text>
          </>
        ) : (
          <Button danger title="Log out" onPress={() => setAsking(true)} />
        )}
      </View>
    </View>
  );
}

const s = StyleSheet.create({
  page: { flex: 1, alignItems: 'center', padding: 24, paddingTop: 48 },
  avatar: {
    width: 88, height: 88, borderRadius: 44, backgroundColor: colors.primary,
    alignItems: 'center', justifyContent: 'center',
  },
  name: { color: colors.text, fontSize: 24, fontWeight: '800', marginTop: 16 },
  dim: { color: colors.dim, fontSize: 16, marginTop: 4 },
  box: { alignSelf: 'stretch', marginTop: 40 },
  question: { color: colors.text, fontSize: 18, textAlign: 'center', marginBottom: 16 },
  link: { color: colors.dim, textAlign: 'center', fontSize: 16, padding: 16 },
});
