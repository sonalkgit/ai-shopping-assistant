import React from 'react'

export default function ProductList({ products, favorites, onToggleFavorite }) {
  return (
    <>
      {products.map(p => (
        <div key={p.id} className="card product">
          <img src={p.image} alt={p.title} />
          <div className="spread">
            <div style={{ fontWeight: 700 }}>{p.title}</div>
            <div className="badge">₹{p.price}</div>
          </div>
          <div className="small">{p.brand} • {p.category} • {p.color}</div>
          <div className="row">
            {p.tags.map(t => <div key={t} className="badge">{t}</div>)}
          </div>
          <button className="button" onClick={() => onToggleFavorite(p.id)}>
            {favorites.includes(p.id) ? '★ Saved' : '☆ Save'}
          </button>
        </div>
      ))}
    </>
  )
}
