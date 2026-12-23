import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { AuthProvider, useAuth } from './src/AuthContext';
import { Home } from './src/Home';
import { LoginScreen } from './src/LoginScreen';
import { colors } from './src/theme';
import { WalletProvider } from './src/WalletContext';

function Root() {
  const { token, ready } = useAuth();
  if (!ready) return null;
  if (!token) return <LoginScreen />;

  // The wallet only exists while the user is logged in,
  // so logging out also clears the balance and history.
  return (
    <WalletProvider>
      <Home />
    </WalletProvider>
  );
}

export default function App() {
  return (
    <SafeAreaProvider>
      <SafeAreaView style={{ flex: 1, backgroundColor: colors.bg }}>
        <StatusBar style="light" />
        <AuthProvider>
          <Root />
        </AuthProvider>
      </SafeAreaView>
    </SafeAreaProvider>
  );
}
