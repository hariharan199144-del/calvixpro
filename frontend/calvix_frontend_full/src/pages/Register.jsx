import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext.jsx'

export default function Register() {
  const [form, setForm] = useState({ full_name: '', email: '', password: '' })
  const { register, error } = useAuth()
  const navigate = useNavigate()

  function updateField(field, value) {
    setForm((prev) => ({ ...prev, [field]: value }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    const success = await register(form)
    if (success) navigate('/dashboard')
  }

  return (
    <div className="auth-page">
      <form className="auth-card" onSubmit={handleSubmit}>
        <h1>Create Calvix account</h1>
        <p>Start your AI-powered nutrition journey.</p>
        {error && <div className="error-box">{error}</div>}
        <label>Full name</label>
        <input value={form.full_name} onChange={(e) => updateField('full_name', e.target.value)} placeholder="Hari Haran" required />
        <label>Email</label>
        <input value={form.email} onChange={(e) => updateField('email', e.target.value)} type="email" placeholder="you@example.com" required />
        <label>Password</label>
        <input value={form.password} onChange={(e) => updateField('password', e.target.value)} type="password" placeholder="Minimum 6 characters" required />
        <button className="primary-button" type="submit">Create Account</button>
        <span className="auth-note">Already registered? <Link to="/login">Login</Link></span>
      </form>
    </div>
  )
}
