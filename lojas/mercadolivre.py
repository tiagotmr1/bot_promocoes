import requests

def buscar_ml(keyword="notebook"):
    url = f"https://api.mercadolibre.com/sites/MLB/search?q={keyword}&limit=3"
    r = requests.get(url)
    data = r.json()
    produtos = []
    for item in data["results"]:
        nome = item["title"]
        preco = item["price"]
        link = item["permalink"]
        produtos.append((nome, preco, link))
    return produtos
