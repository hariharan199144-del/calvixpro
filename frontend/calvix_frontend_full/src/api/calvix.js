import api, { clearAuthToken, persistAuthToken } from './client'

// =========================
// AUTH
// =========================

export async function registerUser(payload) {
  const response = await api.post('/auth/register', payload)
  return response.data
}

export async function loginUser(email, password) {
  const formData = new FormData()
  formData.append('username', email)
  formData.append('password', password)

  const response = await api.post('/auth/login', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  })

  if (response.data?.access_token) {
    persistAuthToken(response.data.access_token, response.data.token_type || 'bearer')
  }

  return response.data
}

export async function getCurrentUser() {
  const response = await api.get('/auth/me')
  return response.data
}

export function logoutUser() {
  clearAuthToken()
}

// =========================
// HEALTH PROFILE
// =========================

export async function getHealthProfile() {
  const response = await api.get('/health-profile/')
  return response.data
}

export async function saveHealthProfile(payload) {
  const response = await api.post('/health-profile/', payload)
  return response.data
}

// =========================
// DASHBOARD SUMMARY
// =========================

export async function getDailySummary() {
  const response = await api.get('/health-profile/')
  const profile = response.data

  return {
    bmi: profile.bmi,
    bmi_category:
      profile.bmi < 18.5
        ? 'Underweight'
        : profile.bmi < 25
          ? 'Normal'
          : profile.bmi < 30
            ? 'Overweight'
            : 'Obese',
    estimated_daily_calories: 2200,
    protein_goal_g: Math.round(profile.weight_kg * 1.5),
    water_goal_ml: Math.round(profile.weight_kg * 35),
  }
}

// =========================
// FOODS
// =========================

export async function getFoods() {
  const response = await api.get('/foods/')
  return response.data
}

// This function is required by Foods.jsx
export async function listFoods() {
  const response = await api.get('/foods/')
  return response.data
}

export async function searchFoods(name) {
  const response = await api.get('/foods/search', {
    params: { name },
  })

  return response.data
}

// =========================
// CALVIX AI ENGINE
// =========================

export async function generateCalvixAiPlan(payload) {
  const response = await api.post('/calvix-ai/generate', payload)
  return response.data
}

// Old recommendation page support
export async function getFoodRecommendations() {
  const response = await api.post('/calvix-ai/generate', {
    age: 21,
    gender: 'male',
    height_cm: 172,
    weight_kg: 70,
    activity_level: 'moderate',
    goal: 'weight loss',
    medical_conditions: ['none'],
    allergies: ['none'],
    food_preference: 'non-vegetarian',
  })

  return response.data?.data?.recommended_foods || []
}

export async function getPersonalizedFoodRecommendations() {
  const response = await api.get('/recommendations/foods')
  return response.data || []
}

export async function getGeneratedMealPlan() {
  const response = await api.post('/meal-plans/generate')
  return response.data
}

// =========================
// MEAL PLAN
// =========================

export async function generateMealPlan(payload = {}) {
  const response = await api.post('/calvix-ai/generate', {
    age: Number(payload.age ?? 25),
    gender: payload.gender || 'male',
    height_cm: Number(payload.height_cm ?? 175),
    weight_kg: Number(payload.weight_kg ?? 70),
    activity_level: payload.activity_level || 'moderate',
    goal: payload.goal || 'healthy diet',
    medical_conditions: Array.isArray(payload.medical_conditions) ? payload.medical_conditions : ['none'],
    allergies: Array.isArray(payload.allergies) ? payload.allergies : ['none'],
    food_preference: payload.food_preference || 'mixed',
  })
  return response.data
}

export async function getMealPlan() {
  return null
}

// =========================
// CHAT
// =========================

// This function is required by Chat.jsx
export async function sendChatMessage(message) {
  try {
    const response = await api.post('/chat/', {
      message,
    })

    return response.data
  } catch (error) {
    return {
      response: 'Calvix could not reach the chat service right now. Please try again in a moment.',
    }
  }
}

export async function getNotifications() {
  const response = await api.get('/notifications/')
  return response.data
}

export async function createReminderNotifications() {
  const response = await api.post('/notifications/reminders')
  return response.data
}