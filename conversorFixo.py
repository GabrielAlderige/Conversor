def obterTaxas():
    taxas = {
        "BRL": {
            "USD": 0.20,
            "EUR": 0.18,
            "BRL": 1
        },
        "USD": {
            "USD": 1,
            "EUR": 0.92,
            "BRL": 5
        },
        "EUR": {
            "USD": 1.09,
            "EUR": 1,
            "BRL": 5.45
        }
    }

    return taxas



def converter(valor, moedaOrigem, moedaDestino, taxas):
    if moedaOrigem not in taxas:
        return None, f"Conversão para '{moedaOrigem}' não encontrada"
    
    if moedaDestino not in taxas:
        return None, f"Conversão para '{moedaDestino}' não encontrada"
    
    taxa = taxas[moedaOrigem][moedaDestino]

    resultado = round(valor * taxa, 2)

    return resultado, None


def exibirMenu():
    print("""
            ╔══════════════════════════════╗
            ║   CONVERSOR DE MOEDAS 💱     ║
            ║   BRL · USD · EUR            ║
            ╚══════════════════════════════╝
          
            Moedas disponíveis:
            BRL — Real Brasileiro
            USD — Dólar Americano
            EUR — Euro""")
    
def obterNumero(mensagem):
    while True:
        entrada = input(mensagem)
        try:
            valor = float(entrada)
            if valor<=0:
                print("Digite um valor maior que zero")
                continue
            return valor
        except ValueError:
            print("Valor invalido, utilize numeros")


def obterMoedas(mensagem, moedasValidas):
    while True:
        etradaMoeda = input(mensagem).strip().upper()
        if etradaMoeda in moedasValidas:
            return etradaMoeda
        print(f"Moeda invalida, escolha entre: {', '.join(moedasValidas)}\n")


def main():
    taxas = obterTaxas()
    moedas_validas = list(taxas.keys())

    exibirMenu()

    while True:
        print("--" * 32)

        valor = obterNumero("Digite o valor a converter: ")
        origem = obterMoedas("De (BRL/USD/EUR): ", moedas_validas)
        destino = obterMoedas("Para (BRL/USD/EUR): ", moedas_validas)

        resultado, erro = converter(valor, origem, destino, taxas)

        if erro:
            print(f"Erro: {erro}\n")

        else:
            print(f"\n  {valor:.2f} {origem} = {resultado:.2f} {destino}")
            print(f"  (taxa usada: 1 {origem} = {taxas[origem][destino]} {destino})\n")

        
        continuar = input("deseja continuar? (S/N)").strip().lower()
        if continuar != "s":
            print("\nAté mais\n")
            break


if __name__ == "__main__":
    main()



