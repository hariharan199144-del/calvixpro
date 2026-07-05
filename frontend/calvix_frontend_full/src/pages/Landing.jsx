import { Link } from 'react-router-dom'
import { Activity, Apple, Bot, ClipboardList, ShieldCheck } from 'lucide-react'

export default function Landing() {
  return (
    <div className="landing-page">
      <header className="landing-header">
        <div className="brand public-brand">
          <div className="brand-icon"><Activity size={24} /></div>
          <div>
            <strong>Calvix</strong>
            <span>AI Nutrition & Health Assistant</span>
          </div>
        </div>
        <div className="header-actions">
          <Link className="ghost-link" to="/login">Login</Link>
          <Link className="primary-link" to="/register">Get Started</Link>
        </div>
      </header>

      <section className="hero">
        <div>
          <span className="pill">Personalized nutrition guidance</span>
          <h1>Build healthier food habits with Calvix AI.</h1>
          <p>
            Calvix helps users create health profiles, calculate nutrition targets,
            search foods, generate meal plans, and get AI-powered food suggestions.
          </p>
          <div className="hero-actions">
            <Link className="primary-link big" to="/register">Start Calvix</Link>
            <Link className="ghost-link big" to="/login">I already have an account</Link>
          </div>
          <p className="disclaimer">Calvix provides nutrition support, not medical diagnosis. Consult a doctor for serious health issues.</p>
        </div>
        <div className="hero-card">
          <h3>Today's AI Plan</h3>
          <div className="mini-plan"><strong>Breakfast</strong><span>Oats + banana + nuts</span></div>
          <div className="mini-plan"><strong>Lunch</strong><span>Rice + dal + vegetables</span></div>
          <div className="mini-plan"><strong>Dinner</strong><span>Chapati + protein + salad</span></div>
        </div>
      </section>

      <section className="feature-grid public-features">
        <div className="feature-card"><Apple /><h3>Food Recommendations</h3><p>Suggests foods based on profile, goal, and health condition.</p></div>
        <div className="feature-card"><ClipboardList /><h3>Meal Planner</h3><p>Generates breakfast, lunch, snacks, and dinner plans.</p></div>
        <div className="feature-card"><Bot /><h3>AI Chat</h3><p>Ask nutrition questions and get personalized replies.</p></div>
        <div className="feature-card"><ShieldCheck /><h3>Secure Profiles</h3><p>JWT login and protected health profile APIs.</p></div>
      </section>
    </div>
  )
}
