import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export function getStoredToken() {
  return (
    localStorage.getItem('token') ||
    localStorage.getItem('access_token') ||
    localStorage.getItem('authToken') ||
    localStorage.getItem('calvix_token')
  )
}

export function persistAuthToken(token, tokenType = 'bearer') {
  if (token) {
    localStorage.setItem('token', token)
    localStorage.setItem('access_token', token)
    localStorage.setItem('authToken', token)
    localStorage.setItem('calvix_token', token)
  }

  if (tokenType) {
    localStorage.setItem('token_type', tokenType)
  }
}

export function clearAuthToken() {
  localStorage.removeItem('token')
  localStorage.removeItem('token_type')
  localStorage.removeItem('access_token')
  localStorage.removeItem('authToken')
  localStorage.removeItem('calvix_token')
  localStorage.removeItem('user_email')
}

api.interceptors.request.use(
  (config) => {
    const token = getStoredToken()

    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }

    return config
  },
  (error) => Promise.reject(error)
)

export function getApiError(error) {
  if (error.response?.data?.detail) {
    return error.response.data.detail
  }

  if (error.response?.data?.message) {
    return error.response.data.message
  }

  if (error.message) {
    return error.message
  }

  return 'Something went wrong'
}

export { api }
export default api