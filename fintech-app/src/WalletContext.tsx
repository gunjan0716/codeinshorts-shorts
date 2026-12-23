import { createContext, ReactNode, useContext, useReducer } from 'react';
import { firstTxns, Txn } from './data';

type State = { balance: number; txns: Txn[] };
type Payment = { title: string; paise: number };

export function walletReducer(state: State, pay: Payment): State {
  const valid = Number.isInteger(pay.paise) && pay.paise > 0;
  if (!valid || pay.paise > state.balance) return state;
  const txn = {
    id: state.txns.length + 1,
    title: pay.title,
    paise: -pay.paise,
    date: 'Just now',
  };
  return { balance: state.balance - pay.paise, txns: [txn, ...state.txns] };
}

type Wallet = State & { pay: (payment: Payment) => void };
const WalletContext = createContext<Wallet>(null!);
export const useWallet = () => useContext(WalletContext);

export function WalletProvider({ children }: { children: ReactNode }) {
  const [state, pay] = useReducer(walletReducer, {
    balance: 5355500,
    txns: firstTxns,
  });
  return (
    <WalletContext.Provider value={{ ...state, pay }}>
      {children}
    </WalletContext.Provider>
  );
}
