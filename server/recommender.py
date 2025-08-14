import json, re, os

DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'products.json')

def _load_products():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)

def heuristic_search(query: str):
    q = (query or '').lower().strip()
    products = _load_products()

    # try to extract a budget number like "under 2000"
    nums = re.findall(r'\d+', q)
    budget = int(nums[-1]) if nums else None

    # keywords (remove numbers)
    keywords = [w for w in re.sub(r'\d+', ' ', q).split() if w]

    scored = []
    for p in products:
        text = f"{p['title']} {p['brand']} {p['category']} {p['color']} {' '.join(p['tags'])}".lower()
        score = 0
        for k in keywords:
            if k in text:
                score += 2
        if budget is not None and p['price'] <= budget:
            score += 3
        # slight price preference to show variety
        score += max(0, 3 - (p['price'] / 1000))
        scored.append({**p, 'score': score})

    scored.sort(key=lambda x: x['score'], reverse=True)
    return scored[:12]

def get_all_products():
    return _load_products()
