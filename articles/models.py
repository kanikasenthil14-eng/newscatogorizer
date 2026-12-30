from pymongo import MongoClient
from django.conf import settings

# ── MongoDB connection ──────────────────────────────────────────────────────
def get_collection():
    client = MongoClient(settings.MONGO_URI)
    db = client[settings.MONGO_DB_NAME]
    return db['articles']

# ── Keyword map for auto-detection ─────────────────────────────────────────
CATEGORY_KEYWORDS = {
    'cricket':       ['cricket', 'wicket', 'batsman', 'bowler', 'ipl', 'odi', 'test match', 'innings'],
    'sports':        ['football', 'tennis', 'basketball', 'athlete', 'tournament', 'championship', 'medal', 'olympic'],
    'school':        ['school', 'student', 'teacher', 'classroom', 'homework', 'principal', 'exam', 'grade'],
    'college':       ['college', 'university', 'campus', 'degree', 'professor', 'semester', 'lecture', 'graduation'],
    'technology':    ['technology', 'software', 'hardware', 'artificial intelligence', 'startup', 'gadget', 'cybersecurity', 'robot', 'smartphone', 'cloud'],
    'health':        ['health', 'hospital', 'doctor', 'medicine', 'fitness', 'wellness', 'vaccine', 'disease', 'surgery', 'mental health'],
    'politics':      ['politics', 'election', 'government', 'minister', 'parliament', 'policy', 'vote', 'president', 'senate', 'democracy'],
    'business':      ['business', 'stock', 'market', 'economy', 'startup', 'revenue', 'investment', 'entrepreneur', 'profit', 'finance'],
    'entertainment': ['movie', 'music', 'celebrity', 'actor', 'actress', 'film', 'album', 'concert', 'award', 'box office'],
}

def detect_category(title: str, content: str) -> str:
    """Return the best-matching category based on keyword frequency."""
    text = (title + ' ' + content).lower()
    scores = {cat: sum(text.count(kw) for kw in kws) for cat, kws in CATEGORY_KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else 'general'

def save_article(article_id: str, title: str, content: str, category: str):
    col = get_collection()
    col.update_one(
        {'article_id': article_id},
        {'$set': {'article_id': article_id, 'title': title, 'content': content, 'category': category}},
        upsert=True,
    )

def delete_article(article_id: str):
    col = get_collection()
    col.delete_one({'article_id': article_id})

def get_related(category: str, keywords: list, exclude_id: str, limit: int = 5) -> list:
    """Fetch articles in the same category, ranked by keyword overlap."""
    col = get_collection()
    candidates = list(col.find({'category': category, 'article_id': {'$ne': exclude_id}}))

    def score(article):
        text = (article['title'] + ' ' + article['content']).lower()
        return sum(text.count(kw) for kw in keywords)

    candidates.sort(key=score, reverse=True)
    return candidates[:limit]
