
import {
  useCallback,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";

import {
  AuthContext,
  type AuthUser,
  type LoginCredentials,
} from "./AuthContext";

import { login as loginApi, me } from "../api/endpoints";
import { clearToken, setToken } from "../api/client";

interface AuthProviderProps {
  children: ReactNode;
}

export function AuthProvider({ children }: AuthProviderProps) {
  const [user, setUser] = useState<AuthUser | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  // Khôi phục phiên đăng nhập.
  useEffect(() => {
    let active = true;

    async function restoreSession() {
      const token = localStorage.getItem("oj_token");

      if (!token) {
        if (active) {
          setUser(null);
          setIsLoading(false);
        }
        return;
      }

      try {
        const currentUser = await me();

        if (active) {
          setUser(currentUser);
        }
      } catch {
        clearToken();

        if (active) {
          setUser(null);
        }
      } finally {
        if (active) {
          setIsLoading(false);
        }
      }
    }

    void restoreSession();

    return () => {
      active = false;
    };
  }, []);

  // Đăng nhập.
  const login = useCallback(
    async (credentials: LoginCredentials) => {
      const response = await loginApi(credentials);

      setToken(response.token);
      setUser(response.user);
    },
    [],
  );

  // Đăng xuất.
  const logout = useCallback(() => {
    clearToken();
    setUser(null);
  }, []);

  const value = useMemo(
    () => ({
      user,
      isAuthenticated: user !== null,
      isLoading,
      login,
      logout,
    }),
    [user, isLoading, login, logout],
  );

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}
