import React, { useEffect, useState } from 'react'
import { getProducts, searchProducts, getFavorites, addFavorite, removeFavorite } from './api.js'
import SearchBar from './components/SearchBar.jsx'
import ProductList from './components/ProductList.jsx'
import ChatAssistant from './components/ChatAssistant.jsx'
import Header from './components/Header.jsx'

export default function App() {
  const [results, setResults] = useState([])
  const [favorites, setFavorites] = useState([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    (async () => {
      const { products } = await getProducts()
      setResults(products)
      const fav = await getFavorites()
      setFavorites(fav.favorites || [])
    })()
  }, [])

  const handleSearch = async (q) => {
    setLoading(true)
    try {
      const { results } = await searchProducts(q)
      setResults(results || [])
    } finally {
      setLoading(false)
    }
  }

  const toggleFavorite = async (id) => {
    let data
    if (favorites.includes(id)) {
      data = await removeFavorite(id)
    } else {
      data = await addFavorite(id)
    }
    setFavorites(data.favorites || [])
  }

  return (
    <div className="container">
      <Header />
      <div className="card" style={{ marginBottom: 16 }}>
        <SearchBar onSearch={handleSearch} loading={loading} />
      </div>
      <div className="grid">
        <ProductList
          products={results}
          favorites={favorites}
          onToggleFavorite={toggleFavorite}
        />
      </div>
      <div className="card" style={{ marginTop: 16 }}>
        <ChatAssistant />
      </div>
      <div className="footer">
        Built with ❤️ — AI Personal Shopping Assistant
      </div>
    </div>
  )
}
