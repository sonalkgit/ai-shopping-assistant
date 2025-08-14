# AI Personal Shopping Assistant (Flask + React)

A resume-ready full-stack project that showcases **AI + web dev** skills.

**Stack**
- **Backend:** Python Flask, Flask-CORS, python-dotenv, optional OpenAI
- **Frontend:** React + Vite
- **Storage:** JSON files for demo (swap to MongoDB/Postgres later)
- **AI:** OpenAI Chat (optional). Falls back to a heuristic recommender if no API key.

## Features
- Natural language product search (e.g., "black dress under 2000")
- AI chat stylist (OpenAI if key set, otherwise fallback text)
- Favorites (stored locally in JSON)
- Clean, modern UI
- Ready for deployment (Render for backend, Netlify/Vercel for frontend)

---

## Quick Start

### 1) Backend (Flask)
```bash
cd server
cp .env.example .env    # add your OPENAI_API_KEY (optional)
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Backend runs on: http://localhost:5050

### 2) Frontend (React + Vite)
```bash
cd ../client
npm install
npm run dev
```
Frontend runs on: http://localhost:5173

> No OpenAI key? The app still works with a heuristic recommender.

---

## Environment (server/.env)
```
PORT=5050
OPENAI_API_KEY=
ALLOWED_ORIGIN=http://localhost:5173
```

---

## Project Structure
```
ai-personal-shopping-assistant-flask/
  server/
    app.py
    recommender.py
    openai_client.py
    data/products.json
    data/favorites.json
    requirements.txt
    .env.example
  client/
    index.html
    vite.config.js
    src/
      main.jsx
      App.jsx
      api.js
      components/
        SearchBar.jsx
        ProductList.jsx
        ChatAssistant.jsx
        Header.jsx
      styles.css
    package.json
  README.md
```

## Resume Bullets
- Built a full-stack **AI shopping assistant** (React + Flask) with natural language search & chat stylist.
- Designed REST APIs, integrated OpenAI with graceful fallback, and implemented favorites.
- Tech: React (Vite), Flask, Flask-CORS, python-dotenv, JSON storage (DB-ready), OpenAI API.
