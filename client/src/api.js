export async function searchProducts(query) {
  const res = await fetch('/api/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query })
  });
  return res.json();
}

export async function getProducts() {
  const res = await fetch('/api/products');
  return res.json();
}

export async function chatAssistant(message, context={}) {
  const res = await fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, context })
  });
  return res.json();
}

export async function getFavorites() {
  const res = await fetch('/api/favorites');
  return res.json();
}
export async function addFavorite(id) {
  const res = await fetch('/api/favorites', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id })
  });
  return res.json();
}
export async function removeFavorite(id) {
  const res = await fetch(`/api/favorites/${id}`, { method: 'DELETE' });
  return res.json();
}
