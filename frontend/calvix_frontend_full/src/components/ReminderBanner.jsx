import { useEffect, useRef, useState } from 'react'
import { createReminderNotifications, getGeneratedMealPlan, getNotifications, getPersonalizedFoodRecommendations } from '../api/calvix'
import { getApiError } from '../api/client'

export default function ReminderBanner() {
  const [items, setItems] = useState([])
  const [error, setError] = useState('')
  const [permission, setPermission] = useState('default')
  const lastSentRef = useRef(new Set())

  useEffect(() => {
    async function loadNotifications() {
      try {
        const existing = await getNotifications()
        if (existing?.length) {
          setItems(existing)
        } else {
          const created = await createReminderNotifications()
          setItems(created)
        }

        if (typeof window !== 'undefined' && 'Notification' in window) {
          setPermission(Notification.permission)
        }
      } catch (err) {
        setError(getApiError(err))
      }
    }

    loadNotifications()
  }, [])

  useEffect(() => {
    if (typeof window === 'undefined' || !('Notification' in window) || Notification.permission !== 'granted') return

    let cancelled = false

    async function startScheduler() {
      const recommendations = await getPersonalizedFoodRecommendations()
      const mealPlan = await getGeneratedMealPlan().catch(() => null)
      const mealFoodNames = [
        recommendations?.[0]?.name || mealPlan?.meals?.breakfast?.[0] || 'oats',
        recommendations?.[1]?.name || mealPlan?.meals?.lunch?.[0] || 'salad',
        recommendations?.[2]?.name || mealPlan?.meals?.dinner?.[0] || 'vegetables',
        recommendations?.[3]?.name || mealPlan?.meals?.snack?.[0] || 'fruit',
      ]

      const sendNotification = (title, body) => {
        if (cancelled) return
        const key = `${new Date().toDateString()}-${title}-${body}`
        if (lastSentRef.current.has(key)) return
        lastSentRef.current.add(key)
        new Notification(title, { body })
      }

      const schedule = () => {
        const now = new Date()
        const hour = now.getHours()
        const minute = now.getMinutes()
        const slotKey = `${hour}:${minute}`

        if (hour >= 8 && hour <= 20 && minute % 40 === 0) {
          sendNotification('Hydration reminder', 'Drink a glass of water now to stay on track.')
        }

        if (slotKey === '8:0') {
          sendNotification('Breakfast reminder', `Have a healthy breakfast with ${mealFoodNames[0]}.`)
        }
        if (slotKey === '10:30') {
          sendNotification('Snack reminder', `A light snack like ${mealFoodNames[3]} fits well right now.`)
        }
        if (slotKey === '13:0') {
          sendNotification('Lunch reminder', `Time for lunch. Try ${mealFoodNames[1]} with a balanced side.`)
        }
        if (slotKey === '16:0') {
          sendNotification('Snack reminder', `Have a small snack such as ${mealFoodNames[3]} to keep energy steady.`)
        }
        if (slotKey === '19:0') {
          sendNotification('Dinner reminder', `Dinner time. Choose ${mealFoodNames[2]} for a nourishing meal.`)
        }
      }

      schedule()
      const timer = window.setInterval(schedule, 60_000)
      return () => window.clearInterval(timer)
    }

    const timerCleanup = startScheduler()
    return () => {
      cancelled = true
      timerCleanup?.then((cleanup) => cleanup?.())
    }
  }, [permission])

  async function handleEnableNotifications() {
    if (typeof window === 'undefined' || !('Notification' in window)) {
      setError('This browser does not support desktop notifications.')
      return
    }

    const result = await Notification.requestPermission()
    setPermission(result)

    if (result === 'granted') {
      setError('')
    }
  }

  if (!items.length && !error) return null

  return (
    <section className="panel" style={{ marginBottom: '1rem' }}>
      <h2>Reminders</h2>
      {permission !== 'granted' && (
        <button className="primary-button" style={{ marginBottom: '0.75rem' }} onClick={handleEnableNotifications} type="button">
          Enable desktop reminders
        </button>
      )}
      {error ? <p>{error}</p> : items.slice(0, 3).map((item) => (
        <div key={item.id} style={{ marginBottom: '0.5rem' }}>
          <strong>{item.title}</strong>
          <p style={{ margin: '0.25rem 0 0' }}>{item.message}</p>
        </div>
      ))}
    </section>
  )
}
