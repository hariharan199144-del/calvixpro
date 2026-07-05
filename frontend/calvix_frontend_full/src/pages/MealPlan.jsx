import { useState } from 'react'
import { generateMealPlan } from '../api/calvix'
import { getApiError } from '../api/client'
import { getStoredToken } from '../api/client'

function toDisplayText(value, fallback = '') {
  if (value === null || value === undefined) return fallback
  if (typeof value === 'string') return value
  if (typeof value === 'number' || typeof value === 'boolean') return String(value)
  if (Array.isArray(value)) return value.map((item) => toDisplayText(item)).filter(Boolean).join(', ')
  return fallback
}

export default function MealPlan() {
  const [plan, setPlan] = useState(null)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function handleGenerate() {
    setError('')
    setLoading(true)
    try {
      const token = getStoredToken()
      const data = await generateMealPlan({
        age: 25,
        gender: 'male',
        height_cm: 175,
        weight_kg: 70,
        activity_level: 'moderate',
        goal: 'healthy diet',
        medical_conditions: ['none'],
        allergies: ['none'],
        food_preference: 'mixed',
      })

      if (!token) {
        setError('Please log in to generate a meal plan.')
        return
      }

      setPlan(data)
    } catch (err) {
      setError(getApiError(err))
    } finally {
      setLoading(false)
    }
  }

  const mealPlanData = plan?.data?.meal_plan || plan?.meal_plan || plan || {}
  const meals = mealPlanData.breakfast || mealPlanData.lunch || mealPlanData.snack || mealPlanData.dinner
    ? {
        breakfast: mealPlanData.breakfast,
        lunch: mealPlanData.lunch,
        snack: mealPlanData.snack,
        dinner: mealPlanData.dinner,
      }
    : plan?.meals || {}

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Meal Plan Generator</h1>
          <p>Generate a starter meal plan based on your profile and Calvix rules.</p>
        </div>
        <button className="primary-button" onClick={handleGenerate}>{loading ? 'Generating...' : 'Generate Plan'}</button>
      </div>

      {error && <div className="warning-box">{error}. Create your health profile first.</div>}

      {plan ? (
        <div className="content-grid two">
          {Object.entries(meals).map(([mealName, mealValue]) => {
            const foods = mealValue?.foods || []
            const summary = foods.length > 0
              ? foods.map((food) => food.food_name || food.name || food).join(', ')
              : toDisplayText(mealValue, 'No items listed')

            return (
              <section className="panel" key={mealName}>
                <h2>{toDisplayText(mealName)}</h2>
                <p>{toDisplayText(mealValue?.note || summary, 'No items listed')}</p>
                {foods.length > 0 && (
                  <ul>
                    {foods.map((food, index) => (
                      <li key={`${food.food_name || food.name || food}-${index}`}>
                        {food.food_name || food.name || food}
                      </li>
                    ))}
                  </ul>
                )}
              </section>
            )
          })}
          <section className="panel full-panel">
            <h2>Summary</h2>
            <p><strong>Calories:</strong> {mealPlanData.daily_calorie_target ?? plan.total_calories ?? '--'}</p>
            <p><strong>Protein:</strong> {plan.total_protein ?? '--'}</p>
            <p><strong>Carbs:</strong> {plan.total_carbohydrates ?? '--'}</p>
            <p><strong>Fat:</strong> {plan.total_fat ?? '--'}</p>
            <p>{toDisplayText(plan.notes || mealPlanData?.breakfast?.note)}</p>
          </section>
        </div>
      ) : (
        <section className="panel empty-state">
          <h2>No meal plan generated yet</h2>
          <p>Click Generate Plan to create your first Calvix meal plan.</p>
        </section>
      )}
    </div>
  )
}
