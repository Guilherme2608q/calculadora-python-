def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: não é possível dividir por zero!"
    return a / b

def calculadora():
    print("=" * 40)
    print("       BEM-VINDO À CALCULADORA")
    print("=" * 40)

    while True:
        print("\nEscolha uma operação:")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("5 - Sair")

        opcao = input("\nDigite sua opção: ")

        if opcao == "5":
            print("\nAté mais!")
            break

        if opcao not in ["1", "2", "3", "4"]:
            print("Opção inválida! Tente novamente.")
            continue

        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Digite apenas números!")
            continue

        if opcao == "1":
            print(f"\nResultado: {num1} + {num2} = {somar(num1, num2)}")
        elif opcao == "2":
            print(f"\nResultado: {num1} - {num2} = {subtrair(num1, num2)}")
        elif opcao == "3":
            print(f"\nResultado: {num1} x {num2} = {multiplicar(num1, num2)}")
        elif opcao == "4":
            print(f"\nResultado: {num1} ÷ {num2} = {dividir(num1, num2)}")

calculadora()
