import { createContext, ReactNode, useContext, useEffect, useState } from 'react';
import { loginApi } from './api';
import { session } from './session';

type Auth = {
  token: string | null;
  ready: boolean;
  login: (phone: string, pin: string) => Promise<void>;
  logout: () => Promise<void>;
};

const AuthContext = createContext<Auth>(null!);
export const useAuth = () => useContext(AuthContext);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [token, setToken] = useState<string | null>(null);
  const [ready, setReady] = useState(false);

  // App opened again? Restore the saved session.
  useEffect(() => {
    session
      .read()
      .then(setToken)
      .catch(() => setToken(null))
      .finally(() => setReady(true));
  }, []);

  const login = async (phone: string, pin: string) => {
    const newToken = await loginApi(phone, pin);
    await session.save(newToken); // save the token, never the PIN
    setToken(newToken);
  };

  const logout = async () => {
    await session.clear();
    setToken(null);
  };

  return (
    <AuthContext.Provider value={{ token, ready, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}
