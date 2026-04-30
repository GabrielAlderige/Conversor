import requests
import json

URL_API = 'https://open.exchangerate-api.com/v6/latest/USD'

def buscarApi():
    try:
        print("Buscando Cotações ao vivo")
        resposta = requests.get(URL_API, timeout=5)

        resposta.raise_for_status()

        dados = resposta.json()

        return dados["rates"], None
    
    except requests.ConnectionError:
        return None, "Sem conexão"
    except requests.ConnectTimeout:
        return None, "A API demorou tempo demais, tento novamente"
    except Exception as e:
        return None, "Erro inesperado"


def converter_via_usd(valor, origem, destino, rates):
    if origem not in rates or destino not in rates:
        return None, "Moeda nao reconhecida pela API"

    
    valor_em_usd = valor / rates[origem]

    resultado = valor_em_usd * rates[destino]

    return resultado, None


def main():
    MOEDAS = ["BRL", "USD", "EUR"]

    print("""
╔══════════════════════════════╗
║  CONVERSOR AO VIVO 🌐        ║
║  Cotações em tempo real      ║
╚══════════════════════════════╝
""")
    
    rates, erro = buscarApi()
    if erro:
        print(f"Não foi possivel conectar: {erro}")
        print("Desconectando programa")
        return
    
    print("Cotações carregadas com sucesso")

    while True:
        print("--" * 32)
        try:
            valor = float(input("Digite um valor a ser convertido: "))
        except ValueError:
            print("Digite um numero valido \n")

        origem = input("Digite a moeda de origem: BRL, USD, EUR").strip().upper()
        destino = input("Digite a moeda de destino: BRL, USD, EUR").strip().upper()

        if origem not in MOEDAS or destino not in MOEDAS:
            print("Moedas invalidas, por favor digite um valida")
            continue

        resultado, erro = converter_via_usd(valor, origem, destino, rates)

        if erro:
            print(f"Erro: {erro}")
        else:
            print(f"Valor: {valor}, convertido de {origem} para {destino} = {resultado:.2f}\n")

        continuar = input("Deseja continuar convertendo? S/N").strip().lower()

        if continuar != "s":
            print("Até Logo")
            break


if __name__ == '__main__':
    main()            








