from flask import Flask, render_template
import urllib.request
import xml.etree.ElementTree as ET
import os

app = Flask(__name__)

def fetch_cyber_news():
    url = "https://thehackernews.com/rss.xml"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as response:
            data = response.read()
            root = ET.fromstring(data)
            articles = []
            for item in root.findall('.//item')[:10]:
                articles.append({
                    'title': item.find('title').text,
                    'link': item.find('link').text,
                    'description': item.find('description').text[:200] + "..."
                })
            return articles
    except Exception as e:
        return [{'title': 'Error fetching news', 'link': '#', 'description': str(e)}]

@app.route('/')
def home():
    news_items = fetch_cyber_news()
    return render_template('index.html', news=news_items)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
