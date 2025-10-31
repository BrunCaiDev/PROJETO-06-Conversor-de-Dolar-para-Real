import requests

def obter_cotacao():
    """Obtém a cotação atual do dólar em relação ao real (BRL/USD)."""
    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        resposta = requests.get(url, timeout=5)
        dados = resposta.json()
        cotacao = float(dados["USDBRL"]["bid"])
        return cotacao
    except Exception as e:
        print("⚠️ Erro ao obter cotação:", e)
        return None


def converter_dolar_para_real(valor_usd, cotacao):
    return valor_usd * cotacao


def converter_real_para_dolar(valor_brl, cotacao):
    return valor_brl / cotacao


def main():
    print("💵=== Conversor Dólar ↔ Real ===")
    
    cotacao = obter_cotacao()
    if not cotacao:
        print("Não foi possível obter a cotação. Verifique sua conexão.")
        return

    print(f"\n📈 Cotação atual: 1 USD = R$ {cotacao:.2f}")

    while True:
        print("\n1. Converter Dólar → Real")
        print("2. Converter Real → Dólar")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            try:
                valor = float(input("Digite o valor em Dólares (USD): "))
                resultado = converter_dolar_para_real(valor, cotacao)
                print(f"💰 {valor:.2f} USD = R$ {resultado:.2f}")
            except ValueError:
                print("⚠️ Valor inválido!")

        elif opcao == "2":
            try:
                valor = float(input("Digite o valor em Reais (BRL): "))
                resultado = converter_real_para_dolar(valor, cotacao)
                print(f"💰 R$ {valor:.2f} = {resultado:.2f} USD")
            except ValueError:
                print("⚠️ Valor inválido!")

        elif opcao == "0":
            print("👋 Encerrando o conversor. Até logo!")
            break
        else:
            print("⚠️ Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()