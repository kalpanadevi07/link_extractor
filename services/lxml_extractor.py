import requests
from lxml import html
from urllib.parse import urljoin

def extract_lxml_links(url: str) -> set:
    res = requests.get(url, timeout=15)
    tree = html.fromstring(res.content)

    return {
        urljoin(url, link)
        for link in tree.xpath("//a/@href")
    }
