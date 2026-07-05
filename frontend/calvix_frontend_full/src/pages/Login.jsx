import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { loginUser } from '../api/calvix'
import { getApiError, persistAuthToken } from '../api/client'

export default function Login() {
  const navigate = useNavigate()

  const [formData, setFormData] = useState({
    email: '',
    password: '',
  })

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleChange = (e) => {
    const { name, value } = e.target

    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }))
  }

  const validateForm = () => {
    if (!formData.email.trim()) {
      return 'Email is required.'
    }

    if (!formData.password.trim()) {
      return 'Password is required.'
    }

    return ''
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')

    const validationError = validateForm()

    if (validationError) {
      setError(validationError)
      return
    }

    try {
      setLoading(true)

      /*
        Backend /auth/login uses OAuth2PasswordRequestForm.
        So loginUser() must send:
        username = email
        password = password
      */
      const data = await loginUser(formData.email.trim(), formData.password)

      if (!data?.access_token) {
        throw new Error('Login failed. Token was not received from backend.')
      }

      persistAuthToken(data.access_token, data.token_type || 'bearer')

      // Optional: keep user email for sidebar/profile display
      localStorage.setItem('user_email', formData.email.trim())

      navigate('/dashboard')
    } catch (err) {
      setError(getApiError(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="auth-header">
          <div className="brand-icon">⌁</div>
          <div>
            <h1>Welcome Back</h1>
            <p>Login to continue using Calvix AI Nutrition.</p>
          </div>
        </div>

        {error && (
          <div className="warning-box">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="auth-form">
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              id="email"
              name="email"
              type="email"
              placeholder="Enter your email"
              value={formData.email}
              onChange={handleChange}
              autoComplete="email"
              disabled={loading}
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">Password</label>
            <input
              id="password"
              name="password"
              type="password"
              placeholder="Enter your password"
              value={formData.password}
              onChange={handleChange}
              autoComplete="current-password"
              disabled={loading}
            />
          </div>

          <button type="submit" className="primary-button" disabled={loading}>
            {loading ? 'Logging in...' : 'Login'}
          </button>
        </form>

        <p className="auth-footer">
          Don&apos;t have an account?{' '}
          <Link to="/register">Create account</Link>
        </p>
      </div>
    </div>
  )
}