import { Platform } from 'react-native';
import * as SecureStore from 'expo-secure-store';

// Android keeps this value encrypted with the Keystore.
// SecureStore has no web version, so the web preview keeps it in memory.
const KEY = 'session_token';
let memory: string | null = null;
const web = Platform.OS === 'web';

export const session = {
  read: async () => (web ? memory : SecureStore.getItemAsync(KEY)),
  save: async (token: string) => {
    if (web) memory = token;
    else await SecureStore.setItemAsync(KEY, token);
  },
  clear: async () => {
    if (web) memory = null;
    else await SecureStore.deleteItemAsync(KEY);
  },
};
