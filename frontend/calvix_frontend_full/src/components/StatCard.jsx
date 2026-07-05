export default function StatCard({ title, value, subtitle }) {
  return (
    <div className="stat-card">
      <span>{title}</span>
      <strong>{value}</strong>
      {subtitle && <small>{subtitle}</small>}
    </div>
  )
}
