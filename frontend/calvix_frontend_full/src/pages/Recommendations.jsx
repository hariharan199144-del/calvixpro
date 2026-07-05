import { useEffect, useState } from 'react'
import StatCard from '../components/StatCard'
import { getStoredToken } from '../api/client'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

const fallbackProfile = {
  age: 25,
  gender: 'male',
  height_cm: 175,
  weight_kg: 70,
  activity_level: 'moderate',
  goal: 'healthy diet',
  medical_conditions: ['none'],
  allergies: ['none'],
  food_preference: 'mixed',
}

function toDisplayText(value, fallback = '') {
  if (value === null || value === undefined) return fallback
  if (typeof value === 'string') return value
  if (typeof value === 'number' || typeof value === 'boolean') return String(value)
  if (Array.isArray(value)) return value.map((item) => toDisplayText(item)).filter(Boolean).join(', ')
  return fallback
}

export default function Recommendations() {
  const [aiResult, setAiResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const normalizeList = (value) => {
    if (!value) return ['none']

    if (Array.isArray(value)) {
      return value.length > 0 ? value : ['none']
    }

    if (typeof value === 'string') {
      return value
        .split(',')
        .map((item) => item.trim())
        .filter(Boolean)
    }

    return ['none']
  }

  const getToken = () => {
    return getStoredToken()
  }

  const generateAiRecommendation = async () => {
    setLoading(true)
    setError('')

    try {
      const token = getToken()

      if (!token) {
        throw new Error('Login token not found. Please login again.')
      }

      // Step 1: Get saved health profile from backend
      let profile = fallbackProfile
      const profileResponse = await fetch(`${API_BASE_URL}/health-profile/`, {
        method: 'GET',
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      if (profileResponse.ok) {
        const fetchedProfile = await profileResponse.json()
        profile = {
          ...fallbackProfile,
          ...fetchedProfile,
          medical_conditions: normalizeList(fetchedProfile?.medical_conditions),
          allergies: normalizeList(fetchedProfile?.allergies),
        }
      } else if (profileResponse.status !== 404) {
        throw new Error('Unable to load your health profile right now.')
      }

      // Step 2: Send profile to ML-powered Calvix AI engine
      const aiResponse = await fetch(`${API_BASE_URL}/calvix-ai/generate`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          age: Number(profile.age),
          gender: toDisplayText(profile.gender, fallbackProfile.gender),
          height_cm: Number(profile.height_cm),
          weight_kg: Number(profile.weight_kg),
          activity_level: toDisplayText(profile.activity_level, fallbackProfile.activity_level),
          goal: toDisplayText(profile.goal, fallbackProfile.goal),
          medical_conditions: normalizeList(profile.medical_conditions),
          allergies: normalizeList(profile.allergies),
          food_preference: toDisplayText(profile.food_preference, fallbackProfile.food_preference),
        }),
      })

      let data = null
      try {
        data = await aiResponse.json()
      } catch (_) {
        data = null
      }

      if (!aiResponse.ok) {
        const detail =
          (typeof data?.detail === 'string' && data.detail) ||
          (typeof data?.message === 'string' && data.message) ||
          (data && typeof data === 'object' ? JSON.stringify(data) : '') ||
          'Failed to generate AI recommendation.'
        throw new Error(detail)
      }

      if (!data?.success) {
        const detail = toDisplayText(data?.details || data?.error, 'ML engine failed.')
        throw new Error(detail)
      }

      setAiResult(data.data || null)
    } catch (err) {
      const message = err?.message || (err && typeof err === 'object' ? JSON.stringify(err) : 'Something went wrong.')
      setError(message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    generateAiRecommendation()
  }, [])

  const nutrition = aiResult?.nutrition
  const mealPlan = aiResult?.meal_plan
  const recommendedFoods = aiResult?.recommended_foods || []
  const recipes = aiResult?.recommended_recipes || []
  const shoppingList = aiResult?.shopping_list || []
  const explanation = aiResult?.explanation

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>AI Recommendations</h1>
          <p>ML-powered nutrition, meal plan, recipes, and shopping list generated from your health profile.</p>
        </div>

        <button onClick={generateAiRecommendation} disabled={loading}>
          {loading ? 'Generating...' : 'Regenerate Plan'}
        </button>
      </div>

      {error && (
        <div className="warning-box">
          {error}
        </div>
      )}

      <div className="stats-grid">
        <StatCard
          title="BMI Category"
          value={nutrition?.Category || '--'}
          subtitle={`BMI: ${nutrition?.BMI || '--'}`}
        />

        <StatCard
          title="Calories"
          value={nutrition?.Calories ? `${nutrition.Calories} kcal` : '--'}
          subtitle="Daily target"
        />

        <StatCard
          title="Protein"
          value={nutrition?.Protein ? `${nutrition.Protein} g` : '--'}
          subtitle="Daily goal"
        />

        <StatCard
          title="Water"
          value={nutrition?.Water ? `${nutrition.Water} L` : '--'}
          subtitle="Daily goal"
        />
      </div>

      <section className="panel">
        <h2>Recommended Foods</h2>

        <div className="cards-list">
          {recommendedFoods.length === 0 ? (
            <p>No food recommendations yet.</p>
          ) : (
            recommendedFoods.map((food, index) => (
              <div className="food-card" key={`${food.food_name || food.name}-${index}`}>
                <strong>{food.food_name || food.name}</strong>
                <p>ML Score: {food.ml_score ? food.ml_score.toFixed(2) : '--'}</p>
                <span>
                  {food.calories ? `${food.calories} kcal` : 'Calories pending'}
                  {food.protein ? ` • ${food.protein}g protein` : ''}
                  {food.carbs ? ` • ${food.carbs}g carbs` : ''}
                  {food.fat ? ` • ${food.fat}g fat` : ''}
                </span>
              </div>
            ))
          )}
        </div>
      </section>

      <section className="panel">
        <h2>Meal Plan</h2>

        {!mealPlan ? (
          <p>No meal plan generated yet.</p>
        ) : (
          <div className="cards-list">
            {['breakfast', 'lunch', 'snack', 'dinner'].map((meal) => (
              <div className="food-card" key={meal}>
                <strong>{meal.toUpperCase()}</strong>
                <p>{mealPlan[meal]?.note || 'Meal suggestion'}</p>

                <ul>
                  {(mealPlan[meal]?.foods || []).map((food, index) => (
                    <li key={index}>
                      {food.food_name} - {food.calories} kcal
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        )}
      </section>

      <section className="panel">
        <h2>Recommended Recipes</h2>

        <div className="cards-list">
          {recipes.length === 0 ? (
            <p>No recipe recommendations yet.</p>
          ) : (
            recipes.slice(0, 5).map((recipe, index) => (
              <div className="food-card" key={`${recipe.title}-${index}`}>
                <strong>{recipe.title}</strong>
                <p>Matched foods: {(recipe.matched_foods || []).join(', ')}</p>
                <span>Recipe score: {recipe.score}</span>
              </div>
            ))
          )}
        </div>
      </section>

      <section className="panel">
        <h2>Shopping List</h2>

        <div className="cards-list">
          {shoppingList.length === 0 ? (
            <p>No shopping list generated yet.</p>
          ) : (
            shoppingList.map((item, index) => (
              <div className="food-card" key={`${item.item}-${index}`}>
                <strong>{item.item}</strong>
                <p>Meal: {item.meal}</p>
                <span>Quantity: {item.quantity}</span>
              </div>
            ))
          )}
        </div>
      </section>

      <section className="panel">
        <h2>Explanation</h2>

        {!explanation ? (
          <p>No explanation generated yet.</p>
        ) : (
          <div className="warning-box">
            <strong>{toDisplayText(explanation.message, 'Calvix AI Explanation')}</strong>
            <p>{toDisplayText(explanation.summary)}</p>
            <p>{toDisplayText(explanation.safety_note)}</p>
          </div>
        )}
      </section>
    </div>
  )
}