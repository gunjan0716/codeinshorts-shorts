import { FlatList } from 'react-native';
import { TxnRow } from './ui';
import { useWallet } from './WalletContext';

export function HistoryScreen() {
  const { txns } = useWallet();
  return (
    <FlatList
      contentContainerStyle={{ padding: 20 }}
      data={txns}
      keyExtractor={(txn) => String(txn.id)}
      renderItem={({ item }) => <TxnRow txn={item} />}
    />
  );
}
