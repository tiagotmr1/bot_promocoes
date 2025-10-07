import requests

def buscar_shopee(keyword="notebook"):
    url = f"https://shopee.com.br/api/v4/search/search_items?by=relevancy&keyword={keyword}&limit=3&newest=0&order=desc&page_type=search"
    r = requests.get(url)
    data = r.json()
    produtos = []
    for item in data["items"]:
        nome = item["item_basic"]["name"]
        preco = item["item_basic"]["price"] / 100000
        link = f"https://shopee.com.br/product/{item['item_basic']['shopid']}/{item['item_basic']['itemid']}"
        produtos.append((nome, preco, link))
    return produtos