import React, { useState } from 'react'

export default function SearchBar({ onSearch, loading }) {
  const [q, setQ] = useState('black dress under 2000')

  const submit = (e) => {
    e.preventDefault()
    onSearch(q)
  }

  return (
    <form onSubmit={submit} className="row">
      <input
        className="input"
        placeholder="Describe what you want (e.g., black sneakers under 1500)"
        value={q}
        onChange={(e) => setQ(e.target.value)}
      />
      <button className="button" disabled={loading}>
        {loading ? 'Searching…' : 'Search'}
      </button>
    </form>
  )
}
