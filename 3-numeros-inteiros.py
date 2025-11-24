def menor_numero(a, b, c):
    """
    Retorna o menor entre três números inteiros.
    """
    menor = a
    if b < menor:
        menor = b
    if c < menor:
        menor = c
    return menor


def main():
    print("=== Determinar o menor número ===")

    while True:
        try:
            a = int(input("Digite o primeiro número: "))
            b = int(input("Digite o segundo número: "))
            c = int(input("Digite o terceiro número: "))
            break
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.\n")

    menor = menor_numero(a, b, c)

    print(f"\nO menor número é: {menor}")


# Executar o programa
if __name__ == "__main__":
    main()

