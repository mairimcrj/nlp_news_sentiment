import requests
import xml.etree.ElementTree as ET

def fetch_bbc_headlines():
    url = "https://feeds.bbci.co.uk/news/rss.xml"
    response = requests.get(url)

    root = ET.fromstring(response.content)

    headlines = []

    for item in root.iter('item'):
        title = item.find('title')
        if title is not None:
            headlines.append(title.text)
    return headlines

