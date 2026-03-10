import requests
from bs4 import BeautifulSoup

def get_sitemap_urls(sitemap_url):
    response = requests.get(sitemap_url)
    soup = BeautifulSoup(response.content, "xml")

    urls = []
    for loc in soup.find_all("loc"):
        urls.append(loc.text)

    return urls