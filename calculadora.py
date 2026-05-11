def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Erro: divisão por zero não é permitida.")
    return a / b

def obter_numero(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Erro: por favor, insira um número válido.")

def obter_operacao():
    operacoes = {
        "1": ("+", somar),
        "2": ("-", subtrair),
        "3": ("*", multiplicar),
        "4": ("/", dividir),
    }

    print("\nEscolha a operação:")
    print("  1 → Adição       (+)")
    print("  2 → Subtração    (-)")
    print("  3 → Multiplicação(*)")
    print("  4 → Divisão      (/)")

    while True:
        escolha = input("\nDigite o número da operação (1-4): ").strip()
        if escolha in operacoes:
            return operacoes[escolha]
        print("Erro: opção inválida. Escolha entre 1 e 4.")

def calculadora():
    print("=" * 40)
    print("       CALCULADORA PYTHON")
    print("=" * 40)

    while True:
        simbolo, operacao = obter_operacao()

        a = obter_numero("Digite o primeiro número: ")
        b = obter_numero("Digite o segundo número:  ")

        try:
            resultado = operacao(a, b)
            print(f"\n  {a} {simbolo} {b} = {resultado}")
        except ZeroDivisionError as e:
            print(f"\n  {e}")

        print("\n" + "-" * 40)
        continuar = input("Deseja fazer outro cálculo? (s/n): ").strip().lower()
        if continuar != "s":
            print("\nAté mais!")
            break
        print()

if __name__ == "__main__":
    calculadora()
