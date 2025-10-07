import requests
from bs4 import BeautifulSoup

def buscar_amazon(keyword="notebook"):
    url = f"https://www.amazon.com.br/s?k={keyword}"
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")
    produtos = []
    for item in soup.select(".s-result-item")[:3]:
        nome = item.select_one("h2 a span")
        preco = item.select_one(".a-price-whole")
        link = item.select_one("h2 a")
        if nome and preco and link:
            produtos.append((
                nome.text.strip(),
                float(preco.text.replace(".", "").replace(",", ".")),
                "https://www.amazon.com.br" + link["href"]
            ))
    return produtos