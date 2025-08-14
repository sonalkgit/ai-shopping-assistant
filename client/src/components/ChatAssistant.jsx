import React, { useState } from 'react'
import { chatAssistant } from '../api.js'

export default function ChatAssistant() {
  const [input, setInput] = useState('What should I pair with a black dress for an evening party?')
  const [reply, setReply] = useState('Ask me anything about styling, budgets or alternatives.')

  const send = async (e) => {
    e.preventDefault()
    const { reply } = await chatAssistant(input, { source: 'chat-box' })
    setReply(reply)
  }

  return (
    <div>
      <div style={{ marginBottom: 8, fontWeight: 700 }}>AI Stylist</div>
      <div style={{ marginBottom: 12 }} className="small">{reply}</div>
      <form onSubmit={send} className="row">
        <input
          className="input"
          value={input}
          onChange={e => setInput(e.target.value)}
        />
        <button className="button">Send</button>
      </form>
    </div>
  )
}
