import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { getCurrentUser, loginUser, registerUser } from '../api/auth'
import { clearAuthToken, getApiError, getStoredToken, persistAuthToken } from '../api/client'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [token, setToken] = useState(getStoredToken())
  const [loading, setLoading] = useState(Boolean(getStoredToken()))
  const [error, setError] = useState('')

  useEffect(() => {
    async function loadUser() {
      if (!token) {
        setLoading(false)
        return
      }
      try {
        const me = await getCurrentUser()
        setUser(me)
      } catch (err) {
        clearAuthToken()
        setToken(null)
        setUser(null)
      } finally {
        setLoading(false)
      }
    }
    loadUser()
  }, [token])

  async function login(email, password) {
    setError('')
    try {
      const data = await loginUser(email, password)
      persistAuthToken(data.access_token, data.token_type || 'bearer')
      setToken(data.access_token)
      const me = await getCurrentUser()
      setUser(me)
      return true
    } catch (err) {
      setError(getApiError(err))
      return false
    }
  }

  async function register(payload) {
    setError('')
    try {
      await registerUser(payload)
      await login(payload.email, payload.password)
      return true
    } catch (err) {
      setError(getApiError(err))
      return false
    }
  }

  function logout() {
    clearAuthToken()
    setToken(null)
    setUser(null)
  }

  const value = useMemo(() => ({
    user,
    token,
    loading,
    error,
    isAuthenticated: Boolean(user && token),
    login,
    register,
    logout,
    setError
  }), [user, token, loading, error])

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) throw new Error('useAuth must be used inside AuthProvider')
  return context
}
