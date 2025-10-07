from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def gerar_texto(nome, preco, link):
    prompt = f"Crie um texto curto e chamativo, com emojis, para divulgar uma promoção do produto '{nome}' custando R$ {preco:.2f}. Inclua o link {link} e incentive o clique."
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8
    )
    return resposta.choices[0].message.content