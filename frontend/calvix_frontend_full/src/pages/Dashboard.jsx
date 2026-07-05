import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { getDailySummary, getHealthProfile } from '../api/calvix'
import { getApiError } from '../api/client'
import { useAuth } from '../context/AuthContext'
import StatCard from '../components/StatCard'
import ReminderBanner from '../components/ReminderBanner'

export default function Dashboard() {
  const { user } = useAuth()
  const [profile, setProfile] = useState(null)
  const [summary, setSummary] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    async function loadData() {
      try {
        const health = await getHealthProfile()
        setProfile(health)
        const daily = await getDailySummary()
        setSummary(daily)
      } catch (err) {
        setError(getApiError(err))
      }
    }
    loadData()
  }, [])

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Dashboard</h1>
          <p>Welcome, {user?.full_name}. Here is your Calvix health overview.</p>
        </div>
        <Link className="primary-link" to="/health-profile">Update Profile</Link>
      </div>

      {error && <div className="warning-box">{error}. Create your health profile to unlock recommendations.</div>}

      <div className="stats-grid">
        <StatCard title="BMI" value={profile?.bmi ?? '--'} subtitle={summary?.bmi_category || 'Create profile'} />
        <StatCard title="Daily Calories" value={summary?.estimated_daily_calories ? `${summary.estimated_daily_calories} kcal` : '--'} subtitle="Estimated target" />
        <StatCard title="Protein Goal" value={summary?.protein_goal_g ? `${summary.protein_goal_g} g` : '--'} subtitle="Daily target" />
        <StatCard title="Water Goal" value={summary?.water_goal_ml ? `${summary.water_goal_ml} ml` : '--'} subtitle="Daily target" />
      </div>

      <ReminderBanner />

      <div className="content-grid two">
        <section className="panel">
          <h2>Health Profile</h2>
          {profile ? (
            <div className="detail-list">
              <p><strong>Age:</strong> {profile.age}</p>
              <p><strong>Gender:</strong> {profile.gender}</p>
              <p><strong>Height:</strong> {profile.height_cm} cm</p>
              <p><strong>Weight:</strong> {profile.weight_kg} kg</p>
              <p><strong>Goal:</strong> {profile.goal || 'Not set'}</p>
              <p><strong>Conditions:</strong> {profile.medical_conditions || 'None'}</p>
            </div>
          ) : <p>No health profile yet.</p>}
        </section>

        <section className="panel">
          <h2>AI Notes</h2>
          {summary?.notes?.length ? (
            <ul className="note-list">
              {summary.notes.map((note, index) => <li key={index}>{note}</li>)}
            </ul>
          ) : <p>Calvix will show personalized notes after your profile is created.</p>}
        </section>
      </div>
    </div>
  )
}
