def mult_table(a, b):
    for i in range(a, b):
        for j in range(a, b):
            produto = i * j
            print(str(i) + " x " + str(j) + " = " + str(produto))
        print()

def ler_numero(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            return valor
        except ValueError:
            print("Erro: Insira um número inteiro válido. Tente novamente.")

def ler_continuar(mensagem):
    while True:
        resposta = input(mensagem).lower().strip()
        if resposta == "s" or resposta == "n":
            return resposta
        else:
            print("Erro: digite apenas 's' para sim ou 'n' para não.")

print("=" * 50)
print("TABELA DE MULTIPLICAÇÃO".center(50))
print("=" * 50)

continuar = "s"

while continuar == "s":
    print("")
    print("Gere sua tabela de multiplicação aqui!")
    
    a = ler_numero("Insira o índice de início: ")
    b = ler_numero("Insira o índice de parada: ")
    
    if a >= b:
        print("")
        print("Erro: O índice de início deve ser menor que o índice de parada.")
        print("")
    else:
        print("")
        print("-" * 50)
        mult_table(a, b)
        print("-" * 50)
    
    print("")
    continuar = ler_continuar("Deseja gerar outra tabela? (s/n): ")

print("")
print("Programa encerrado.")