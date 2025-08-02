import requests
from bs4 import BeautifulSoup
from newspaper import Article

def fetch_article_text(url):
    if not url or not url.strip():
        return "⚠️ URL is empty or invalid."

    try:
        article = Article(url)
        article.download()
        article.parse()

        if not article.text.strip():
            return "⚠️ Could not extract article content. Try a different source."

        return article.text

    except Exception as e:
        # Fallback to basic scraping if newspaper3k fails
        try:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            paragraphs = soup.find_all('p')
            content = ' '.join(p.text for p in paragraphs)

            if not content.strip():
                return f"⚠️ Failed to extract readable content from the page."
            return content
        except Exception as inner_e:
            return f"❌ Failed to fetch article: {e}\nFallback failed too: {inner_e}"

