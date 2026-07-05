import { useState } from 'react'
import { sendChatMessage } from '../api/calvix'
import { getApiError } from '../api/client'

export default function Chat() {
  const [message, setMessage] = useState('Can I eat banana if my goal is weight loss?')
  const [messages, setMessages] = useState([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    if (!message.trim()) return
    const userMessage = message
    setMessages((prev) => [...prev, { role: 'user', text: userMessage }])
    setMessage('')
    setLoading(true)
    setError('')
    try {
      const data = await sendChatMessage(userMessage)
      setMessages((prev) => [...prev, { role: 'assistant', text: data.response }])
    } catch (err) {
      setError(getApiError(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page chat-page">
      <div className="page-header">
        <div>
          <h1>Calvix AI Chat</h1>
          <p>Ask nutrition questions and get personalized guidance from Calvix based on your profile.</p>
        </div>
      </div>

      <div className="chat-box">
        {messages.length === 0 ? (
          <div className="empty-state"><h2>Ask Calvix anything</h2><p>Try: “Suggest a healthy dinner for weight loss.”</p></div>
        ) : messages.map((item, index) => (
          <div key={index} className={item.role === 'user' ? 'chat-message user' : 'chat-message assistant'}>
            <strong>{item.role === 'user' ? 'You' : 'Calvix'}</strong>
            <p>{item.text}</p>
          </div>
        ))}
        {loading && <div className="chat-message assistant"><strong>Calvix</strong><p>Thinking...</p></div>}
        {error && <div className="error-box">{error}</div>}
      </div>

      <form className="chat-form" onSubmit={handleSubmit}>
        <input value={message} onChange={(e) => setMessage(e.target.value)} placeholder="Ask about food, meals, calories..." />
        <button className="primary-button" type="submit">Send</button>
      </form>
    </div>
  )
}
