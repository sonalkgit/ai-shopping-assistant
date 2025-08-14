import os, json
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from recommender import heuristic_search, get_all_products
from openai_client import chat_with_openai

load_dotenv()

PORT = int(os.getenv('PORT', '5050'))
ALLOWED_ORIGIN = os.getenv('ALLOWED_ORIGIN', 'http://localhost:5173')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": [ALLOWED_ORIGIN]}})

FAV_PATH = os.path.join(os.path.dirname(__file__), 'data', 'favorites.json')
print("sssssssss",OPENAI_API_KEY)

def _read_favorites():
    if not os.path.exists(FAV_PATH):
        return {"favorites": []}
    with open(FAV_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

def _write_favorites(data):
    with open(FAV_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

@app.get('/api/health')
def health():
    return jsonify({"ok": True})

@app.get('/api/products')
def products():
    return jsonify({"products": get_all_products()})

@app.post('/api/search')
def search():
    body = request.get_json(force=True, silent=True) or {}
    query = (body.get('query') or '').strip()
    if not query:
        return jsonify({"error": "Query required"}), 400
    try:
        results = heuristic_search(query)
        return jsonify({"results": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.post('/api/chat')
def chat():
    body = request.get_json(force=True, silent=True) or {}
    message = (body.get('message') or '').strip()
    context = body.get('context') or {}
    if not message:
        return jsonify({"error": "message required"}), 400
    try:
        reply = None
        if OPENAI_API_KEY:
            msgs = [
                {"role": "system", "content": "You are a helpful shopping stylist. Keep replies under 120 words."},
                {"role": "user", "content": f"User context: {json.dumps(context)}"},
                {"role": "user", "content": f"Question: {message}"}
            ]
            reply = chat_with_openai(OPENAI_API_KEY, msgs)
        if not reply:
            reply = "Try neutral basics: a denim jacket over a solid tee with white sneakers. Set your budget and color, and I will refine results."
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.get('/api/favorites')
def get_favorites():
    return jsonify(_read_favorites())

@app.post('/api/favorites')
def add_favorite():
    body = request.get_json(force=True, silent=True) or {}
    pid = body.get('id')
    if not pid:
        return jsonify({"error": "id required"}), 400
    data = _read_favorites()
    if pid not in data['favorites']:
        data['favorites'].append(pid)
        _write_favorites(data)
    return jsonify(data)

@app.delete('/api/favorites/<pid>')
def remove_favorite(pid):
    data = _read_favorites()
    data['favorites'] = [x for x in data['favorites'] if x != pid]
    _write_favorites(data)
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT, debug=True)
