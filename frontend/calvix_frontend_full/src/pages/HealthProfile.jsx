import { useEffect, useState } from 'react'
import { getHealthProfile, saveHealthProfile } from '../api/calvix'
import { getApiError } from '../api/client'

const initialForm = {
  age: 21,
  gender: 'male',
  height_cm: 172,
  weight_kg: 70,
  activity_level: 'moderate',
  goal: 'weight_loss',
  medical_conditions: 'none',
  allergies: 'none',
  food_preference: 'non-vegetarian'
}

export default function HealthProfile() {
  const [form, setForm] = useState(initialForm)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    async function loadProfile() {
      try {
        const profile = await getHealthProfile()
        setForm({
          age: profile.age,
          gender: profile.gender,
          height_cm: profile.height_cm,
          weight_kg: profile.weight_kg,
          activity_level: profile.activity_level || '',
          goal: profile.goal || '',
          medical_conditions: profile.medical_conditions || '',
          allergies: profile.allergies || '',
          food_preference: profile.food_preference || ''
        })
      } catch (_) {
        // New users may not have a profile yet.
      }
    }
    loadProfile()
  }, [])

  function updateField(field, value) {
    setForm((prev) => ({ ...prev, [field]: value }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setMessage('')
    setError('')
    try {
      const payload = {
        ...form,
        age: Number(form.age),
        height_cm: Number(form.height_cm),
        weight_kg: Number(form.weight_kg)
      }
      const saved = await saveHealthProfile(payload)
      setMessage(`Profile saved. Your BMI is ${saved.bmi}.`)
    } catch (err) {
      setError(getApiError(err))
    }
  }

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Health Profile</h1>
          <p>Calvix uses this data to personalize food and meal recommendations.</p>
        </div>
      </div>

      <form className="panel form-grid" onSubmit={handleSubmit}>
        {message && <div className="success-box full">{message}</div>}
        {error && <div className="error-box full">{error}</div>}

        <div>
          <label>Age</label>
          <input type="number" value={form.age} onChange={(e) => updateField('age', e.target.value)} required />
        </div>
        <div>
          <label>Gender</label>
          <select value={form.gender} onChange={(e) => updateField('gender', e.target.value)}>
            <option value="male">Male</option>
            <option value="female">Female</option>
            <option value="other">Other</option>
          </select>
        </div>
        <div>
          <label>Height (cm)</label>
          <input type="number" value={form.height_cm} onChange={(e) => updateField('height_cm', e.target.value)} required />
        </div>
        <div>
          <label>Weight (kg)</label>
          <input type="number" value={form.weight_kg} onChange={(e) => updateField('weight_kg', e.target.value)} required />
        </div>
        <div>
          <label>Activity Level</label>
          <select value={form.activity_level} onChange={(e) => updateField('activity_level', e.target.value)}>
            <option value="sedentary">Sedentary</option>
            <option value="light">Lightly Active</option>
            <option value="moderate">Moderately Active</option>
            <option value="very_active">Very Active</option>
            <option value="extra_active">Extra Active</option>
          </select>
        </div>
        <div>
          <label>Goal</label>
          <select value={form.goal} onChange={(e) => updateField('goal', e.target.value)}>
            <option value="weight_loss">Weight Loss</option>
            <option value="weight_gain">Weight Gain</option>
            <option value="maintain">Maintain Weight</option>
            <option value="muscle_gain">Muscle Gain</option>
            <option value="healthy_living">Healthy Living</option>
          </select>
        </div>
        <div>
          <label>Medical Conditions</label>
          <input value={form.medical_conditions} onChange={(e) => updateField('medical_conditions', e.target.value)} placeholder="diabetes, blood pressure, none" />
        </div>
        <div>
          <label>Allergies</label>
          <input value={form.allergies} onChange={(e) => updateField('allergies', e.target.value)} placeholder="nuts, milk, none" />
        </div>
        <div className="full">
          <label>Food Preference</label>
          <input value={form.food_preference} onChange={(e) => updateField('food_preference', e.target.value)} placeholder="vegetarian, non-vegetarian, vegan" />
        </div>
        <button className="primary-button full" type="submit">Save Health Profile</button>
      </form>
    </div>
  )
}
