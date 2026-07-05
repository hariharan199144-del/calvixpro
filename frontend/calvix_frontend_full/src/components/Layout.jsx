import { Link, NavLink, Outlet, useNavigate } from 'react-router-dom'
import { Activity, Apple, Bot, ClipboardList, Home, LogOut, Search, UserCircle } from 'lucide-react'
import { useAuth } from '../context/AuthContext'

const links = [
  { to: '/dashboard', label: 'Dashboard', icon: Home },
  { to: '/health-profile', label: 'Health Profile', icon: UserCircle },
  { to: '/foods', label: 'Foods', icon: Search },
  { to: '/recommendations', label: 'Recommendations', icon: Apple },
  { to: '/meal-plan', label: 'Meal Plan', icon: ClipboardList },
  { to: '/chat', label: 'AI Chat', icon: Bot }
]

export default function Layout() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  function handleLogout() {
    logout()
    navigate('/')
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <Link to="/dashboard" className="brand">
          <div className="brand-icon"><Activity size={24} /></div>
          <div>
            <strong>Calvix</strong>
            <span>AI Nutrition</span>
          </div>
        </Link>

        <nav className="nav-links">
          {links.map(({ to, label, icon: Icon }) => (
            <NavLink key={to} to={to} className={({ isActive }) => isActive ? 'nav-link active' : 'nav-link'}>
              <Icon size={18} />
              <span>{label}</span>
            </NavLink>
          ))}
        </nav>

        <div className="sidebar-footer">
          <div className="user-chip">
            <div className="avatar">{user?.full_name?.[0]?.toUpperCase() || 'U'}</div>
            <div>
              <strong>{user?.full_name}</strong>
              <span>{user?.email}</span>
            </div>
          </div>
          <button className="ghost-button" onClick={handleLogout}><LogOut size={16} /> Logout</button>
        </div>
      </aside>

      <main className="main-content">
        <Outlet />
      </main>
    </div>
  )
}
