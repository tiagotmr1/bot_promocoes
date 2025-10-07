from apscheduler.schedulers.blocking import BlockingScheduler
from lojas.shopee import buscar_shopee
from lojas.mercadolivre import buscar_ml
from lojas.amazon import buscar_amazon
from utils.ia import gerar_texto
from utils.telegram_bot import enviar_mensagem

def rotina_promocoes():
    print("🔎 Buscando novas promoções...")

    for func in [buscar_shopee, buscar_ml, buscar_amazon]:
        produtos = func("smartwatch")
        for nome, preco, link in produtos:
            texto = gerar_texto(nome, preco, link)
            enviar_mensagem(texto)

scheduler = BlockingScheduler()
scheduler.add_job(rotina_promocoes, "interval", minutes=30)

print("🤖 Bot de promoções rodando 24h...")
scheduler.start()