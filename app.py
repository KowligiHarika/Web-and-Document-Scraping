from pathlib import Path
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup

def extract_html(html):
    soup=BeautifulSoup(html,'html.parser')
    for tag in soup(['script','style']): tag.decompose()
    return soup.get_text(' ',strip=True)

def extract(source):
    if urlparse(source).scheme in ('http','https'):
        response=requests.get(source,timeout=15)
        response.raise_for_status()
        return extract_html(response.text)
    path=Path(source)
    if path.suffix.lower() not in ('.html','.htm','.txt'): raise ValueError('Use HTML or TXT files')
    data=path.read_text(encoding='utf-8')
    return extract_html(data) if path.suffix.lower()!='.txt' else data

if __name__=='__main__':
    print(extract(input('Public URL or local HTML/TXT path: ')))
