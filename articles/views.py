from django.shortcuts import render, redirect
from .models import detect_category, save_article, get_related, get_collection, CATEGORY_KEYWORDS, delete_article

def home(request):
    return render(request, 'articles/home.html')

def article_form(request):
    if request.method == 'POST':
        title       = request.POST.get('title', '').strip()
        content     = request.POST.get('content', '').strip()
        custom_cat  = request.POST.get('custom_category', '').strip().lower()

        if not (title and content):
            return render(request, 'articles/form.html', {'error': 'Title and content are required.'})

        # Auto-generate article ID
        import time
        article_id = f"ART_{int(time.time())}"

        # Use custom category if provided, otherwise auto-detect
        category = custom_cat if custom_cat else detect_category(title, content)

        save_article(article_id, title, content, category)

        # Build keyword list from the article text for similarity search
        text = (title + ' ' + content).lower().split()
        keywords = list({w for w in text if len(w) > 4})  # simple stopword-free keywords

        related = get_related(category, keywords, exclude_id=article_id)

        return render(request, 'articles/result.html', {
            'article_id': article_id,
            'title':      title,
            'category':   category,
            'related':    related,
        })

    return render(request, 'articles/form.html')


def delete_article_view(request, article_id):
    if request.method == 'POST':
        delete_article(article_id)
        category = request.POST.get('category', '')
        return redirect(f'/browse/?category={category}')
    return redirect('/browse/')


def browse_by_category(request):
    col = get_collection()
    category = request.GET.get('category', '').strip().lower()
    articles = []
    categories = sorted(col.distinct('category'))
    if category:
        articles = list(col.find({'category': category}, {'_id': 0}))
    return render(request, 'articles/browse.html', {
        'categories': categories,
        'selected':   category,
        'articles':   articles,
    })


def stats(request):
    col = get_collection()
    # Get all distinct categories actually present in the database
    categories = sorted(col.distinct('category'))
    data = [{'category': cat, 'count': col.count_documents({'category': cat})} for cat in categories]
    total = col.count_documents({})
    return render(request, 'articles/stats.html', {'data': data, 'total': total})
